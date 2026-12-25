---
tags: [viet-ho-so-du-thau, happy]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read]
append_system_prompt: 'Người dùng không trả lời thêm trong phiên này.'
---

Soát chéo các bảng của gói xây lắp “Đường vào bãi Lồng Đèn”. Nêu hai vị trí cho từng chỗ lệch. (Dữ liệu GIẢ LẬP để kiểm thử.)

HSMT, yêu cầu kỹ thuật trang 6: thời gian thi công không quá 120 ngày tính từ ngày bàn giao mặt bằng (ngày thứ 1); cần 3 ô tô tự đổ. Bảng kê hạng mục trang 7 có 5 nhóm, theo thứ tự: chuẩn bị mặt bằng, thoát nước, nền đường, mặt đường, hoàn trả.

tien-do.pdf, trang 1. Tổng thời gian tính theo ngày kết thúc lớn nhất.
| Mã | Hạng mục | Bắt đầu | Kết thúc | Số ngày | Việc phải xong trước | Thiết bị dùng |
|---|---|---:|---:|---:|---|---|
| T-01 | Chuẩn bị mặt bằng | 1 | 15 | 15 | | |
| T-02 | Thoát nước | 16 | 45 | 30 | T-01 | |
| T-03 | Nền đường | 46 | 85 | 40 | T-02 | TB-01, TB-02 |
| T-04 | Mặt đường | 86 | 125 | 45 | T-03 | |
| T-05 | Hoàn trả | 126 | 135 | 10 | T-04 | |

thiet-bi.pdf, trang 1:
| Mã | Thiết bị | Số lượng kê | Có mặt từ ngày | Đến ngày | Hạng mục dùng |
|---|---|---:|---:|---:|---|
| TB-01 | Máy lu rung | 1 | 46 | 70 | T-03 |
| TB-02 | Ô tô tự đổ | 2 | 46 | 85 | T-03 |

don-du-thau.pdf, trang 1, mục Thời gian thi công: 120 ngày, tính từ ngày bàn giao mặt bằng.
