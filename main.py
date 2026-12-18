"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            if not queue.requests:
                print("Không có yêu cầu đang chờ.")
            else:
                for req_id, phone, amount in queue.requests:
                    print(f"{req_id} | {phone} | {money(amount)}")
            print(f"Đang chờ: {len(queue.requests)} yêu cầu")

        elif choice == "2":
            phone_text = input("Số điện thoại: ")
            amount_text = input("Số tiền: ")
            try:
                req_id, phone, amount = submit(queue, phone_text, amount_text)
                print(f"Đã nhận {req_id}: {money(amount)}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            k_text = input("Số yêu cầu cần xử lý: ")
            try:
                done_list = process(queue, k_text)
                for req_id, phone, amount in done_list:
                    print(f"Đã xử lý {req_id} | {phone} | {money(amount)}")
                print(f"Tổng đã xử lý: {len(done_list)} | Còn chờ: {len(queue.requests)} yêu cầu")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, list_ms, linked_ms, deque_ms in bench_drain(SIZES):
                print(f"{n} | {list_ms:.1f} | {linked_ms:.1f} | {deque_ms:.1f}")
            max_n = SIZES[-1]
            list_bytes, deque_bytes = memory_report(max_n)
            print(f"{max_n} phần tử: list {list_bytes} byte, deque {deque_bytes} byte")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")


if __name__ == "__main__":
    main()
