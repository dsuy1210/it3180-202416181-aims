# Câu hỏi thảo luận – Lab 04

## 1. Vì sao chuẩn bị phát hành (`__version__`, `CHANGELOG.md`) trên `master` trước, không sửa trực tiếp trên `release/*`?

- Đảm bảo `master` luôn chứa đầy đủ lịch sử `CHANGELOG.md` và mốc số phiên bản mới nhất, tránh bị thiếu commit khi tách `release/*` tiếp theo.
- Giữ nhánh `release/*` đúng vai trò là **baseline đóng băng** chỉ nhận bản vá hotfix thực sự khẩn cấp sau khi phát hành.

## 2. Vì sao `release/*` không bao giờ merge ngược vào `master`?

Khi có hotfix, nhánh `release/lab04` chứa các commit riêng của dòng 1.0.x (ví dụ `chore: bump version to 1.0.1` và các ghi chú riêng). Nếu merge ngược toàn bộ `release/*` vào `master`, sẽ gây xung đột phiên bản với `master` (đang ở `1.1.0` hoặc cao hơn) và kéo theo các thay đổi không phù hợp. Thay vào đó, chỉ **cherry-pick -x** đúng commit sửa lỗi sang `master`.

## 3. So sánh Release Flow với GitFlow

| Tiêu chí | Release Flow (học phần) | GitFlow |
|---|---|---|
| Nhánh lâu dài | `master` (cộng các `release/*` theo mốc) | `main` + `develop` |
| Tính năng mới | Tạo từ `master`, merge vào `master` | Tạo từ `develop`, merge vào `develop` |
| Chuẩn bị phát hành | Trên `master` rồi tách `release/*` | Tách `release/*` từ `develop`, sau đó merge vào cả `main` và `develop` |
| Hotfix | Tạo từ `release/*`, sửa rồi cherry-pick sang `master` | Tạo từ `main`, merge vào cả `main` và `develop` |
| Độ phức tạp | Đơn giản, dễ duy trì CI/CD | Nhiều nhánh dài hạn, dễ phát sinh xung đột khi merge hai chiều |

## 4. Vì sao chọn phiên bản `1.0.0` thay vì `0.4.0`?

Theo Semantic Versioning, `0.y.z` biểu thị giai đoạn phát triển ban đầu, API chưa ổn định (Lab 01–03 tương ứng `v0.1.0`–`v0.3.0`). Ở Lab 04, sản phẩm AIMS-mini đã có đầy đủ tính năng lõi (quản lý giỏ hàng, tính tiền/giảm giá, tìm kiếm), có unit test vượt qua và được phát hành chính thức đầu tiên nên chuyển sang **`1.0.0`** để cam kết API ổn định và áp dụng quy tắc tăng MAJOR/MINOR/PATCH rõ ràng.
