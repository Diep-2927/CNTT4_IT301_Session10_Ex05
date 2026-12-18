# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng                  | Dữ liệu nhập (kiểu)                                           | Kết quả in ra khi hợp lệ                                                                                                       | Thông báo trong các bẫy                                                                                                                                                    |
| -------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem hàng đợi            | Không cần nhập thêm (`choice = "1"`, `str`)                   | In từng dòng `YCxxxxx \| số điện thoại \| số tiềnđ`, dòng cuối `Đang chờ: N yêu cầu`                                           | Hàng trống: thông báo không có yêu cầu đang chờ và `Đang chờ: 0 yêu cầu`                                                                                                   |
| 2. Gửi yêu cầu             | `phone_text` (`str`), `amount_text` (`str` chuyển sang `int`) | `Đã nhận YCxxxxx: <số tiền>đ.` (thêm vào cuối hàng đợi)                                                                        | SĐT sai: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; Số tiền sai/ngoài khoảng `[1.000, 50.000.000]`: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000` |
| 3. Xử lý yêu cầu           | `k_text` (`str` chuyển sang `int`)                            | In tối đa `k` yêu cầu theo thứ tự FIFO đã xử lý bằng `popleft()` và số yêu cầu còn chờ                                         | `k` không phải số nguyên dương: `Lỗi: Số yêu cầu phải là số nguyên dương`; Hàng đợi trống: `Lỗi: Không có yêu cầu đang chờ`; `k > len(queue)`: xử lý hết số hiện có        |
| 4. Đo ba cách cài hàng đợi | Không cần nhập (`SIZES = (20000, 40000, 80000)`)              | Bảng thời gian (ms) lấy hết `n` phần tử của `list.pop(0)`, `LinkedQueue`, `deque` và số byte của `list`, `deque` ở `n = 80000` | Dựng cấu trúc ngoài vòng đo thời gian; lấy bộ nhớ thực tế trên máy bằng `sys.getsizeof`                                                                                    |
| 5. Thoát                   | `choice = "5"` (`str`)                                        | Thông báo thoát và kết thúc vòng lặp                                                                                           | Nhập menu khác `1-5`: `Lỗi: Vui lòng chọn chức năng từ 1 đến 5` (không dừng chương trình)                                                                                  |

## 2. Luồng chương trình

1. Khởi tạo hàng đợi mẫu `queue = make_queue()` gồm 4 yêu cầu ban đầu (`YC00001` → `YC00004`).
2. Bắt đầu vòng lặp vô hạn:
   - Gọi `show_menu()` và đọc `choice` từ bàn phím.
   - Nếu `choice == "1"`: duyệt `queue.requests` và in danh sách kèm số lượng đang chờ.
   - Nếu `choice == "2"`: đọc `phone_text`, `amount_text`, gọi `submit()`. Bắt `ValueError` để in `Lỗi: <thông báo>` nếu không hợp lệ.
   - Nếu `choice == "3"`: đọc `k_text`, gọi `process()`. Bắt `ValueError` để in `Lỗi: <thông báo>` nếu `k` sai hoặc hàng rỗng.
   - Nếu `choice == "4"`: gọi `bench_drain(SIZES)` in bảng thời gian, sau đó gọi `memory_report(80000)` in dung lượng byte.
   - Nếu `choice == "5"`: in thông báo thoát và `break`.
   - Trường hợp khác: in `Lỗi: Vui lòng chọn chức năng từ 1 đến 5`.

## 3. Thời gian

| Cách          | Lấy một phần tử (Big-O)                                        | Lấy hết n phần tử (Big-O) |
| ------------- | -------------------------------------------------------------- | ------------------------- |
| list.pop(0)   | $O(n)$ (phải dời toàn bộ phần tử còn lại sang trái)            | $O(n^2)$                  |
| LinkedQueue   | $O(1)$ (cập nhật con trỏ `head`)                               | $O(n)$                    |
| deque.popleft | $O(1)$ (cài đặt bằng danh sách liên kết các khối mảng trong C) | $O(n)$                    |

Phiên bản Python, máy đo: _(điền theo máy bạn; số mẫu dưới đây lấy từ đề bài - Python 3.10)_

| n      | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
| ------ | ---------------- | ---------------- | ---------- |
| 20.000 | 26.9             | 3.5              | 0.4        |
| 40.000 | 125.0            | 6.9              | 0.8        |
| 80.000 | 517.9            | 14.5             | 1.6        |

Nhận xét khi `n` gấp đôi (theo số mẫu trên):

- `list.pop(0)`: tăng khoảng **~4.1 – 4.6 lần** (từ 26.9 → 125.0 → 517.9 ms), đúng tính chất $O(n^2)$ (gấp đôi đầu vào thì thời gian gấp ~4 lần).
- `LinkedQueue`: tăng khoảng **~2.0 – 2.1 lần** (từ 3.5 → 6.9 → 14.5 ms), đúng tính chất $O(n)$.
- `deque.popleft`: tăng đúng **2.0 lần** (từ 0.4 → 0.8 → 1.6 ms), đúng tính chất $O(n)$ và nhanh nhất trong cả 3 cách.

## 4. Bộ nhớ

Theo số đo mẫu ở `n = 80.000` phần tử (`sys.getsizeof` chỉ tính vỏ cấu trúc, không tính các đối tượng số nguyên bên trong):

- `list`: `640.056` byte (~8 byte/phần tử cho mảng con trỏ liên tiếp).
- `deque`: `660.624` byte (nhỉnh hơn `list` khoảng ~3.2%, tức ~20.5 KB, do quản lý thêm các con trỏ khối/block).

_(Bạn thay lại bằng 2 con số thực tế in ra khi chạy chức năng 4 trên máy của bạn.)_

## 5. Kết luận

- **So sánh `LinkedQueue` tự cài vs `collections.deque`**:
  - _Tốc độ_: `deque` nhanh hơn khoảng 9 lần ở `n = 80.000` (1.6 ms so với 14.5 ms) vì được viết bằng C và tận dụng bộ nhớ đệm (cache locality) theo từng khối, trong khi `LinkedQueue` tạo và hủy từng đối tượng `Node` trong Python.
  - _Bộ nhớ_: `deque` chỉ tốn hơn `list` một lượng rất nhỏ ở cấu trúc vỏ (~3.2%), còn `LinkedQueue` phải cấp phát hàng chục nghìn đối tượng `Node` riêng lẻ kèm tham chiếu `value` và `next`, tốn nhiều RAM hơn đáng kể.
  - _Công sức bảo trì_: `deque` có sẵn trong thư viện chuẩn Python, đã tối ưu và kiểm thử kỹ, không cần tự bảo trì mã nguồn như `LinkedQueue`.
- **Kết luận cho MoMo**: Sử dụng `collections.deque` cho hàng đợi thanh toán vì đáp ứng hoàn hảo thứ tự FIFO, độ trễ $O(1)$ ổn định ngay cả giờ cao điểm hàng chục nghìn yêu cầu, chi phí bộ nhớ thấp và dễ bảo trì.
