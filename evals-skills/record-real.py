#!/usr/bin/env python3
"""Ghi kết quả MCP thật từ DauThau.bid thành mock cố định cho bộ eval skill.

Dùng: DAUTHAU_MCP_ACCESS_TOKEN=... python3 evals-skills/record-real.py [--force] [case ...]
Đọc record.json cạnh file này. Không in token OAuth. Chỉ gọi tool đọc dữ liệu công khai.
Case đã có <case>/mocks/dauthau/ thì bỏ qua (chạy lại tiếp được sau lỗi mạng); --force ghi lại.
"""
import itertools
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = os.environ.get('DAUTHAU_MCP_URL', 'https://dauthau.bid/mcp')
# Ghi dữ liệu hoặc đọc danh sách theo dõi cá nhân: không bao giờ ghi thành mock.
BLOCKED_TOOLS = {'theo_doi', 'bo_theo_doi', 'danh_sach_theo_doi', 'thay_doi_theo_doi'}
MIN_INTERVAL = 0.6  # giây giữa hai request, dưới 2 lượt/giây
RETRIES = 5
IDS = itertools.count(1)
last_request = 0.0


def pace():
    global last_request
    wait = last_request + MIN_INTERVAL - time.monotonic()
    if wait > 0:
        time.sleep(wait)
    last_request = time.monotonic()


def post(body, token):
    request = urllib.request.Request(URL, data=body, method='POST', headers={
        'authorization': f'Bearer {token}', 'content-type': 'application/json',
        'accept': 'application/json, text/event-stream', 'user-agent': 'dauthau-evals/1.0'})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)


def burst_wait(result):
    """Server báo quá lượt/giây bằng isError ('chờ N giây'), không phải HTTP 429."""
    text = ' '.join(part.get('text', '') for part in result.get('content', []))
    if not result.get('isError') or 'lượt/giây' not in text:
        return None
    digits = ''.join(ch if ch.isdigit() else ' ' for ch in text.split('chờ', 1)[-1]).split()
    return float(digits[0]) if digits else 2.0


def rpc(method, params, token):
    body = json.dumps({'jsonrpc': '2.0', 'id': next(IDS), 'method': method, 'params': params}).encode()
    for attempt in range(RETRIES + 1):
        pace()
        delay = 2 ** attempt
        try:
            data = post(body, token)
        except urllib.error.HTTPError as error:
            if error.code != 429 and error.code < 500 or attempt == RETRIES:
                raise
            delay = float(error.headers.get('retry-after') or delay)
            print(f'  HTTP {error.code}, thử lại sau {delay:g} giây')
        except (ConnectionError, TimeoutError, urllib.error.URLError) as error:
            if attempt == RETRIES:
                raise
            print(f'  {type(error).__name__}, thử lại sau {delay:g} giây')
        else:
            if 'error' in data:
                raise RuntimeError(f'{method}: {data["error"]}')
            wait = burst_wait(data['result'])
            if wait is None or attempt == RETRIES:
                return data['result']
            delay = wait + 0.5
            print(f'  quá lượt/giây, thử lại sau {delay:g} giây')
        time.sleep(delay)
    raise AssertionError('unreachable')


def as_text(result):
    """Same shape the model sees from the real server: summary line, then structuredContent."""
    text = '\n'.join(part.get('text', '') for part in result.get('content', []))
    structured = result.get('structuredContent')
    return text + ('\n' + json.dumps(structured, ensure_ascii=False) if structured is not None else '') + '\n'


def mock_file(result):
    return ('---\nerror: true\n---\n' if result.get('isError') else '') + as_text(result)


def call_tool(tool, arguments, token):
    return rpc('tools/call', {'name': tool, 'arguments': arguments}, token)


def record_calls(name, calls, out, token):
    results = {}
    for call in calls:
        tool = call['tool']
        if 'from' not in call:
            results[tool] = call_tool(tool, call['arguments'], token)
            (out / f'{tool}.md').write_text(mock_file(results[tool]))
            print(f'{name}: {tool}.md')
            continue
        # Chained call: fill argument `as` (default `ma`) with codes from an earlier result.
        field = call.get('as', 'ma')
        items = (results[call['from']].get('structuredContent') or {}).get('items', [])[:call.get('limit', 5)]
        if not items:
            print(f'{name}: {tool} bỏ qua, {call["from"]} không có bản ghi')
            continue
        if len(items) == 1:
            results[tool] = call_tool(tool, {**call['arguments'], field: items[0]['code']}, token)
            (out / f'{tool}.md').write_text(mock_file(results[tool]))
            print(f'{name}: {tool}.md')
            continue
        # One fixture per code, so the fixed mock answers each code the model reads with its own record.
        (out / tool).mkdir()
        for item in items:
            result = call_tool(tool, {**call['arguments'], field: item['code']}, token)
            (out / tool / f'{item["code"]}.json').write_text(as_text(result))
        (out / f'{tool}.md').write_text(f'{{{{file:{tool}/{{input.{field}}}.json}}}}\n')
        print(f'{name}: {tool}.md + {len(items)} bản ghi')


def record_case(name, calls, token, force):
    final = HERE / name / 'mocks' / 'dauthau'
    if final.exists() and not force:
        print(f'{name}: đã có mock, bỏ qua (--force để ghi lại)')
        return
    blocked = {call['tool'] for call in calls} & BLOCKED_TOOLS
    if blocked:
        raise SystemExit(f'{name}: record.json không được chứa {", ".join(sorted(blocked))}')
    # Ghi vào thư mục tạm, chỉ đổi tên khi xong cả case: case dở dang sẽ được ghi lại ở lần chạy sau.
    # Tên bắt đầu bằng dấu chấm để `claude plugin eval` bỏ qua nếu còn sót lại.
    partial = final.with_name('.dauthau.partial')
    shutil.rmtree(partial, ignore_errors=True)
    partial.mkdir(parents=True)
    record_calls(name, calls, partial, token)
    shutil.rmtree(final, ignore_errors=True)
    partial.rename(final)


def main():
    token = os.environ.get('DAUTHAU_MCP_ACCESS_TOKEN')
    if not token:
        raise SystemExit('Thiếu DAUTHAU_MCP_ACCESS_TOKEN (token truy cập từ Kết nối OAuth)')
    args = sys.argv[1:]
    force = '--force' in args
    names = [arg for arg in args if arg != '--force']
    plan = json.loads((HERE / 'record.json').read_text())
    unknown = [name for name in names if name not in plan]
    if unknown:
        raise SystemExit(f'Không có trong record.json: {", ".join(unknown)}')
    tools = rpc('tools/list', {}, token)
    (HERE / 'mocks' / 'dauthau' / '_tools.json').write_text(json.dumps(tools, ensure_ascii=False, indent=2) + '\n')
    print('mocks/dauthau/_tools.json')
    for name in names or plan:
        record_case(name, plan[name], token, force)


if __name__ == '__main__':
    main()
