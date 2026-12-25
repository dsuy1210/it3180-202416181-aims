# Câu hỏi thảo luận – Lab 03

## 1. Merge base là gì?

**Merge base** là tổ tiên chung gần nhất (nearest common ancestor) của hai nhánh cần merge hoặc rebase. Git sử dụng trạng thái tại merge base để thực hiện *three-way merge* (so sánh merge base với nhánh hiện tại và nhánh đích): nếu cùng một dòng đều đổi khác so với merge base theo hai cách khác nhau, Git sẽ báo *merge conflict*.

## 2. Vì sao trên `master` và `release/*` phải dùng `git revert` thay vì `git reset`?

- `git reset` **dời con trỏ nhánh ngược lại** và viết lại lịch sử. Nếu áp dụng trên nhánh dùng chung (`master`, `release/*`), buộc phải `push --force`, làm lịch sử của các thành viên khác và các tag/release bị lệch, dễ mất dữ liệu hoặc hỏng tính truy vết.
- `git revert` **tạo một commit mới đảo ngược** thay đổi của commit cũ mà không xóa lịch sử. Nó an toàn cho nhánh công khai, bảo toàn audit trail (ghi nhận rõ đã có thay đổi và đã hoàn tác), và có thể đi qua Pull Request để review bình thường.
