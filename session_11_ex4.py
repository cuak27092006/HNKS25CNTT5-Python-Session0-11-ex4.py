product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm")
    print("3. Nhập hàng")
    print("4. Báo cáo doanh thu")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    match choice:

        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm:")
                for i in range(len(product_list)):
                    p = product_list[i]

                    if p["quantity"] == 0:
                        status = "Hết hàng"
                    elif p["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(i+1, ". Mã:", p["product_id"],"| Tên:", p["product_name"],"| Giá:", p["price"],"| Tồn:", p["quantity"],"| Đã bán:", p["sold"],"|", status)

        case 2:
            pid = input("Nhập mã sản phẩm: ").strip().upper()
            qty = input("Nhập số lượng mua: ")

            if not qty.isdigit() or int(qty) <= 0:
                print("Số lượng mua không hợp lệ")
                continue

            qty = int(qty)
            found = False

            for p in product_list:
                if p["product_id"] == pid:
                    found = True

                    if qty > p["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                    else:
                        p["quantity"] -= qty
                        p["sold"] += qty
                        print("Thanh toán:", qty * p["price"])
                    break

            if not found:
                print("Không tìm thấy sản phẩm cần bán")

        case 3:
            pid = input("Nhập mã sản phẩm: ").strip().upper()
            qty = input("Nhập số lượng nhập: ")

            if not qty.isdigit() or int(qty) <= 0:
                print("Số lượng nhập không hợp lệ")
                continue

            qty = int(qty)
            found = False

            for p in product_list:
                if p["product_id"] == pid:
                    found = True
                    p["quantity"] += qty
                    print("Nhập hàng thành công")
                    break

            if not found:
                print("Không tìm thấy sản phẩm cần nhập kho")

        case 4:
            total = 0
            has_sale = False

            print("\n===== BÁO CÁO DOANH THU =====")

            for i in range(len(product_list)):
                p = product_list[i]
                revenue = p["price"] * p["sold"]

                if p["sold"] > 0:
                    has_sale = True

                print(i+1, ".", p["product_name"],"| Đã bán:", p["sold"],"| Doanh thu:", revenue)

                total += revenue

            if not has_sale:
                print("Chưa có doanh thu phát sinh.")
            else:
                print("Tổng doanh thu:", total)

        case 5:
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")