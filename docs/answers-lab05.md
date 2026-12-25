# Câu hỏi thảo luận – Lab 05

## 1. Vì sao ở Phần A chưa gắn tag `v1.1.0` ngay khi tạo `release/lab05`?

Tag đã chia sẻ là bất biến (không xóa, không di chuyển). Nếu đã gắn `v1.1.0` trước khi hoàn tất bản vá hotfix, khi cần đưa bản sửa lỗi `search_by_title` vào `release/lab05` ta sẽ buộc phải phát hành `v1.1.1`. Chờ bản vá được kiểm chứng và merge xong mới gắn `v1.1.0` giúp phát hành đúng một baseline hoàn chỉnh.

## 2. Vì sao phải tách commit sửa lỗi và commit nâng phiên bản thành 2 commit riêng?

Commit sửa lỗi (`fix: make search_by_title case-insensitive`) cần được lan truyền sang `master` và `release/lab05`, còn commit nâng phiên bản (`chore: bump version to 1.0.1`) chỉ dành cho dòng `1.0.x` (`release/lab04`). Tách riêng cho phép dùng `git cherry-pick -x <FIX_SHA>` lấy chính xác phần sửa lỗi mà không kéo theo xung đột số phiên bản.

## 3. Ưu và nhược điểm của *upstream first* so với *release first*

| Mô hình | Ưu điểm | Nhược điểm |
|---|---|---|
| **Upstream first** (sửa trên `master`, cherry-pick về `release/*`) | Đảm bảo bản sửa luôn có trên nhánh chính, không bị quên ở các phiên bản tương lai; dễ kiểm thử cùng bộ CI mới nhất. | Khó khi bản phát hành cũ khác biệt nhiều so với `master`, có thể phải viết lại patch để tương thích ngược hoặc kéo nhầm phụ thuộc mới. |
| **Release first** (sửa trên `release/*`, cherry-pick về `master`) | Nhanh chóng tái hiện và vá chính xác môi trường bản đang chạy mà không chịu ảnh hưởng của mã mới trên `master`. | Dễ quên lan truyền bản vá ngược về `master` hoặc các `release/*` khác nếu thiếu bước kiểm toán. |

## 4. Nếu quên lan truyền bản sửa sang `release/lab05`, lệnh nào ở Phần F sẽ phát hiện?

Cả ba nhóm lệnh kiểm toán đều phát hiện được:
1. `git log --all --oneline --grep "cherry picked from commit <FIX_SHA>"` — sẽ chỉ ra **1 commit** (trên `master`) thay vì 2 (thiếu trên `release/lab05`).
2. `git cherry -v origin/release/lab05 origin/release/lab04` — commit sửa lỗi sẽ hiển thị dấu **`+`** (chưa có trên `release/lab05`) thay vì **`-`**.
3. Vòng lặp kiểm tra hành vi trên `v1.0.1`, `v1.1.0`, `master` — phiên bản `v1.1.0` sẽ in **`0`** thay vì `1`.
