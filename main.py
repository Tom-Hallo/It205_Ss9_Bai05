# Bài tập Python
#Input
# Người dùng nhập:
# - Lựa chọn menu: str
# - Mã đơn hàng: str
#Output
# Hiển thị:
# - Danh sách đơn hàng
# - Thông báo cập nhật trạng thái
# - Thông báo lỗi
# - Thông báo hủy đơn
# - Thoát chương trình
#Solution
# Dùng list lưu đơn hàng

# Mỗi đơn hàng:
# "GE001 - PENDING"

# Dùng:
# split(" - ") -> tách mã và trạng thái
# strip() -> xóa khoảng trắng
# upper() -> chuẩn hóa dữ liệu
# for -> tìm đơn hàng
# match case -> xử lý menu

# Khởi tạo danh sách đơn hàng

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu menu sai:
#         Báo lỗi
#         tiếp tục

#     Nếu chọn hiển thị:
#         In danh sách

#     Nếu chọn gán tài xế:
#         Nhập mã đơn
#         Tìm đơn hàng

#         Nếu trạng thái là PENDING:
#             đổi thành ASSIGNED
#         Ngược lại:
#             báo lỗi

#     Nếu chọn cập nhật trạng thái:
#         Nhập mã đơn
#         Tìm đơn hàng

#         Nếu ASSIGNED:
#             đổi thành DELIVERING

#         Nếu DELIVERING:
#             đổi thành COMPLETED

#         Các trạng thái khác:
#             báo lỗi

#     Nếu chọn hủy đơn:
#         Nhập mã đơn
#         Tìm đơn hàng

#         Nếu PENDING hoặc ASSIGNED:
#             đổi thành CANCELLED

#         Các trạng thái khác:
#             báo lỗi

#     Nếu chọn thoát:
#         break

order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")

    menu_list = [
        "1. Hiển thị danh sách đơn hàng",
        "2. Gán tài xế cho đơn hàng",
        "3. Cập nhật trạng thái giao hàng",
        "4. Hủy đơn hàng",
        "5. Thoát chương trình"
    ]

    for item in menu_list:
        print(item)

    choice = input("Nhập lựa chọn: ").strip()

    match choice:

        case "1":

            if not order_list:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("\nDanh sách đơn hàng hiện tại:")

                for index, order in enumerate(order_list, start=1):
                    print(f"{index}. {order}")

        case "2":

            order_code = input(
                "Nhập mã đơn hàng: "
            ).strip().upper()

            found = False

            for index, order in enumerate(order_list):

                code, status = order.split(" - ")

                if code == order_code:

                    found = True

                    if status == "PENDING":

                        order_list[index] = (
                            f"{code} - ASSIGNED"
                        )

                        print("Gán tài xế thành công!")

                    else:
                        print(
                            "Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý."
                        )

                    break

            if not found:
                print("Không tìm thấy mã đơn hàng.")

        case "3":

            order_code = input(
                "Nhập mã đơn hàng: "
            ).strip().upper()

            found = False

            for index, order in enumerate(order_list):

                code, status = order.split(" - ")

                if code == order_code:

                    found = True

                    match status:

                        case "ASSIGNED":

                            order_list[index] = (
                                f"{code} - DELIVERING"
                            )

                            print(
                                "Đơn hàng đã chuyển sang DELIVERING."
                            )

                        case "DELIVERING":

                            order_list[index] = (
                                f"{code} - COMPLETED"
                            )

                            print(
                                "Đơn hàng đã COMPLETED."
                            )

                        case "PENDING":

                            print(
                                "Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng."
                            )

                        case "COMPLETED":

                            print(
                                "Đơn hàng đã hoàn tất, không thể cập nhật tiếp."
                            )

                        case "CANCELLED":

                            print(
                                "Đơn hàng đã bị hủy, không thể cập nhật."
                            )

                    break

            if not found:
                print("Không tìm thấy mã đơn hàng.")

        case "4":

            order_code = input(
                "Nhập mã đơn hàng cần hủy: "
            ).strip().upper()

            found = False

            for index, order in enumerate(order_list):

                code, status = order.split(" - ")

                if code == order_code:

                    found = True

                    if status in ["PENDING", "ASSIGNED"]:

                        order_list[index] = (
                            f"{code} - CANCELLED"
                        )

                        print("Hủy đơn hàng thành công!")

                    elif status == "DELIVERING":

                        print(
                            "Đơn hàng đang được giao, không thể hủy."
                        )

                    elif status == "COMPLETED":

                        print(
                            "Đơn hàng đã hoàn tất, không thể hủy."
                        )

                    elif status == "CANCELLED":

                        print(
                            "Đơn hàng đã được hủy trước đó."
                        )

                    break

            if not found:
                print("Không tìm thấy mã đơn hàng.")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập lại!"
            )