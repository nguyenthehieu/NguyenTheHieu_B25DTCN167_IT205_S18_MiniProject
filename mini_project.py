def show_orders(orders_list):
    """Hiển thị danh sách đơn hàng"""
    if not orders_list:
        print("\n[Lỗi]: Danh sách đơn hàng hiện đang trống!")
        return

    print("\n" + "=" * 80)
    print(f"{'MÃ ĐƠN':<10}{'TÊN ĐẠI LÝ':<30}{'GIÁ TRỊ(VND)':>20}{'TRẠNG THÁI':>20}")
    print("=" * 80)

    for order in orders_list:
        print(
            f"{order['id']:<10}"
            f"{order['name']:<30}"
            f"{order['price']:>20,}"
            f"{order['status']:>20}"
        )

    print("=" * 80)


def create_order(orders_list):
    """Thêm mới đơn hàng"""

    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()
        if order_id:
            break
        print("[Lỗi]: Mã đơn hàng không được để trống!")

    # Kiểm tra trùng mã
    for order in orders_list:
        if order["id"] == order_id:
            print("[Lỗi] ERR-01: Mã đơn hàng này đã tồn tại trong hệ thống!")
            return

    while True:
        agent_name = input("Nhập tên đại lý: ").strip()
        if agent_name:
            break
        print("[Lỗi]: Tên đại lý không được để trống!")

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng: "))

            if price <= 0:
                print("[Lỗi] ERR-02: Giá trị đơn hàng phải là số tiền lớn hơn 0!")
                continue

            break

        except ValueError:
            print("[Lỗi] ERR-02: Giá trị đơn hàng phải là số tiền lớn hơn 0!")

    new_order = {
        "id": order_id,
        "name": agent_name,
        "price": price,
        "status": "Unpaid"
    }

    orders_list.append(new_order)

    print(f"\n[Thành công]: Đã tạo đơn hàng {order_id} thành công!")


def update_payment_status(orders_list):
    """Cập nhật trạng thái thanh toán"""

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in orders_list:

        if order["id"] == order_id:

            if order["status"] == "Paid":
                print("[Lỗi] ERR-04: Đơn hàng này đã được thanh toán trước đó!")
                return

            order["status"] = "Paid"

            print(
                f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN."
            )
            return

    print(f"[Lỗi] ERR-03: Không tìm thấy đơn hàng nào có mã {order_id}!")


def calculate_financials(orders_list):
    """
    Tính doanh thu.
    Return:
    (tong_doanh_thu, phan_tram_chiet_khau, tien_chiet_khau)
    """

    total_revenue = 0

    for order in orders_list:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    discount_percent = 5 if total_revenue >= 100_000_000 else 0
    discount_amount = total_revenue * discount_percent / 100

    return total_revenue, discount_percent, discount_amount


def show_menu():
    print("\n========== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ==========")
    print("1. Xem danh sách đơn hàng")
    print("2. Tạo mới đơn hàng")
    print("3. Cập nhật trạng thái thanh toán")
    print("4. Tính tổng doanh thu & chiết khấu")
    print("5. Thoát chương trình")
    print("===============================================")


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        },
        {
            "id": "HD03",
            "name": "Dai ly Thanh Cong",
            "price": 70000000,
            "status": "Paid"
        }
    ]

    while True:

        show_menu()

        try:
            choice = int(input("Nhập lựa chọn của bạn: "))

            if choice == 1:
                show_orders(orders)

            elif choice == 2:
                create_order(orders)

            elif choice == 3:
                update_payment_status(orders)

            elif choice == 4:
                total, percent, discount = calculate_financials(orders)

                print("\n========== BÁO CÁO DOANH THU ==========")
                print(f"Tổng doanh thu thực tế : {total:,.0f} VND")
                print(f"Chiết khấu áp dụng     : {percent}%")
                print(f"Tiền chiết khấu        : {discount:,.0f} VND")
                print("======================================")

            elif choice == 5:
                print("\nCảm ơn bạn đã sử dụng hệ thống!")
                print("Chương trình kết thúc.")
                break

            else:
                print("[Lỗi] ERR-05: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")

        except ValueError:
            print("[Lỗi] ERR-05: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")


main()