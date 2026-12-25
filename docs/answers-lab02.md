# Câu hỏi thảo luận – Lab 02

## 1. Vì sao phải đồng bộ `master` trước khi gửi PR?

Khi `master` đã đi trước nhánh tính năng, tích hợp sớm ở máy cá nhân giúp phát hiện và xử lý xung đột hoặc lỗi tương thích ngay trước khi reviewer tốn công duyệt. Theo nguyên tắc SCM *"thứ được duyệt = thứ được tích hợp"*, bản kiểm thử và bản review phải chạy trên trạng thái gần nhất với `master`.

## 2. Khi nào không được dùng `git rebase`?

Không rebase các commit **đã được chia sẻ** lên remote cho người khác đang làm việc chung (như `master`, `release/*`, hoặc nhánh tính năng nhiều người cùng checkout). Rebase viết lại SHA commit, buộc phải force push và sẽ làm lịch sử của đồng đội bị lệch hoặc mất commit.

## 3. Nhánh `feature/*` khác `topic/*` ra sao?

- **`feature/*`**: Dành cho tính năng mới của sản phẩm (ví dụ `feature/cart-print`, `feature/search-by-title`).
- **`topic/*`**: Dành cho các thay đổi theo chủ đề không phải tính năng mã nguồn sản phẩm, như tài liệu, template PR, cấu hình CI hoặc chuẩn bị phát hành (ví dụ `topic/pr-template`, `topic/use-case-diagram`, `topic/ci-unit-tests`).
