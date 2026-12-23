#!/usr/bin/env bash
set -euo pipefail

plugin=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
mkdir -p -- "$plugin/dist"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/dauthau-skills.XXXXXX")
trap 'rm -rf -- "$tmp"' EXIT

cd -- "$plugin/skills"
for skill in san-goi-thau ke-hoach-lua-chon-nha-thau ho-so-ben-moi-thau gia-trung-thau theo-doi-goi-thau chien-luoc-gia kiem-tra-tu-cach-nang-luc nganh-xay-dung nganh-tu-van-xay-dung tra-cuu-phap-ly lap-gia-goi-thau ra-soat-ho-so-moi-thau nen-du-thau viet-ho-so-du-thau quy-trinh-theo-quy-che soat-cheo-ho-so-du-thau quy-trinh-dau-thau \
  chuan-bi-ho-so-du-thau sau-mo-thau lap-ke-hoach-lua-chon-nha-thau soan-ho-so-moi-thau checklist-to-chuyen-gia ket-qua-va-hop-dong; do
  zip -q -X -r "$tmp/$skill.zip" "$skill" references
  mv -- "$tmp/$skill.zip" "$plugin/dist/$skill.zip"
  printf 'dist/%s.zip\n' "$skill"
done
