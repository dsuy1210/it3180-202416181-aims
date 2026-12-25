# Câu hỏi thảo luận – Lab 01

## 1. Cấu hình `--global` được lưu ở đâu? Khác gì so với `--local`?

- **`--global`** được lưu trong tệp cấu hình của người dùng (ví dụ `~/.gitconfig` hoặc `C:\Users\<user>\.gitconfig`), áp dụng cho mọi repository của tài khoản đó.
- **`--local`** được lưu trong `.git/config` của riêng repository hiện tại và ghi đè lên `--global` khi có cùng khóa. Dùng khi cần email/tên khác cho một dự án cụ thể (ví dụ dự án trường và dự án cá nhân).

## 2. Vì sao nên dùng `git mv` thay vì kéo thả/xóa rồi tạo lại?

`git mv` vừa di chuyển tệp trong working directory vừa cập nhật staging area ngay lập tức (ghi nhận là `renamed`). Nhờ đó Git theo dõi rõ lịch sử của tệp qua đổi tên (`git log --follow -- aims/cart.py`) và trên tab *Files changed* của PR người review thấy tệp được đổi tên thay vì xóa + thêm lại.

## 3. `release/lab01` có phải baseline không?

Có, xét về mục đích SCM: `release/lab01` đánh dấu trạng thái đã thống nhất để nộp bài Lab 01. Tuy nhiên vì nhánh có thể di chuyển (khi hotfix), trong quản lý cấu hình chuyên nghiệp người ta kết hợp nhánh `release/*` với **annotated tag** (ví dụ `v0.1.0`) không bao giờ di chuyển để định danh baseline bất biến.

## 4. Vì sao không commit thẳng lên `master` dù làm một mình?

- Tạo thói quen tuân thủ quy trình giống dự án nhóm thực tế.
- Tách bạch công việc đang làm dở với trạng thái ổn định của `master`.
- Có điểm kiểm soát (PR, diff tổng thể, CI check) để tự review trước khi tích hợp, và dễ revert một PR hoàn chỉnh khi có sự cố.
