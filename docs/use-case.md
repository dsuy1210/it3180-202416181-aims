# Use Case Diagram – AIMS-mini

## Tác nhân (Actors)

- **Customer**: Người dùng thao tác với giỏ hàng DVD qua chương trình dòng lệnh.

## Sơ đồ ca sử dụng

```mermaid
flowchart LR
    Customer((Customer))
    UC1(["Add DVD to Cart"])
    UC2(["Remove DVD from Cart"])
    UC3(["Print Cart Details"])
    UC4(["Calculate Total Cost"])
    UC5(["Search DVD by Title"])

    Customer --> UC1
    Customer --> UC2
    Customer --> UC3
    Customer --> UC4
    Customer --> UC5
```

## Mô tả ngắn

| Ca sử dụng | Mô tả |
|---|---|
| Add DVD to Cart | Thêm một DVD vào giỏ hàng (giới hạn tối đa 20 đĩa). |
| Remove DVD from Cart | Xóa một DVD khỏi giỏ hàng nếu tồn tại. |
| Print Cart Details | In danh sách DVD trong giỏ hàng và tổng tiền (báo rỗng nếu chưa có đĩa). |
| Calculate Total Cost | Tính tổng giá trị các DVD hiện có trong giỏ hàng. |
| Search DVD by Title | Tìm kiếm DVD theo từ khóa trong tiêu đề. |
