# 1. Phân tích Input / Output
# Dữ liệu đầu vào (Input)


# | Dữ liệu             | Kiểu dữ liệu | Mô tả                  |
# | ------------------- | -----------: | ---------------------- |
# | Lựa chọn menu       |        `str` | Người dùng nhập từ 1–4 |
# | Mã đơn hàng mới     |        `str` | Nhập mã cần thêm       |
# | Mã đơn hàng cần xóa |        `str` | Nhập mã cần xóa        |

# Dữ liệu đầu ra (Output)

# Hiển thị danh sách đơn hàng hiện tại.
# Thông báo thêm thành công.
# Thông báo xóa thành công.
# Thông báo lỗi:
# Danh sách trống.
# Không tìm thấy mã đơn hàng.
# Lựa chọn không hợp lệ.


# 2. Đề xuất giải pháp
# Sử dụng:
# while True
# → giúp chương trình chạy liên tục đến khi người dùng thoát.
# strip()
# → loại bỏ khoảng trắng dư ở đầu và cuối.


# 3. Thiết kế thuật toán (Pseudocode)

# Khởi tạo:
# order_list = ["GE001","GE002","GE003"]

# Lặp vô hạn:

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn = 1:
#         Nếu danh sách rỗng:
#             In danh sách trống
#         Ngược lại:
#             In toàn bộ đơn hàng

#     Nếu lựa chọn = 2:
#         Nhập mã mới
#         Xóa khoảng trắng
#         Chuyển thành chữ hoa
#         Thêm vào danh sách
#         Thông báo thành công

#     Nếu lựa chọn = 3:
#         Nhập mã cần xóa
#         Xóa khoảng trắng
#         Chuyển thành chữ hoa

#         Nếu mã tồn tại:
#             Xóa khỏi danh sách
#             Thông báo thành công
#         Ngược lại:
#             Thông báo không tìm thấy

#     Nếu lựa chọn = 4:
#         In thông báo thoát
#         Dừng chương trình

#     Nếu nhập khác:
#         Thông báo lỗi


# Danh sách đơn hàng ban đầu
order_list = ["GE001", "GE002", "GE003"]

while True:

    # Hiển thị menu
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    # Nhập lựa chọn
    choice = input("Nhập lựa chọn: ")

    # Kiểm tra dữ liệu hợp lệ
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    match choice:

        # Hiển thị danh sách
        case 1:

            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("\nDanh sách đơn hàng hiện tại:")

                for index in range(len(order_list)):
                    print(f"{index + 1}. {order_list[index]}")

        # Thêm đơn hàng
        case 2:

            order_code = input(
                "Nhập mã đơn hàng mới: "
            ).strip().upper()

            order_list.append(order_code)

            print("Thêm đơn hàng thành công!")

        # Xóa đơn hàng
        case 3:

            order_code = input(
                "Nhập mã đơn hàng cần xóa: "
            ).strip().upper()

            if order_code in order_list:

                order_list.remove(order_code)

                print("Xóa đơn hàng thành công!")

            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        # Thoát
        case 4:

            print("Thoát chương trình.")
            break

        # Sai lựa chọn
        case _:

            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")