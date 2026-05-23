laptop = 0
phone = 0
tablet = 0

while True:
    decision = int(input("==== MENU ====\n"
                         "1. Xem báo cáo tồn kho\n"
                         "2. Nhập kho\n"
                         "3. Xuất kho\n"
                         "4. Cảnh báo hàng tồn kho thấp\n"
                         "5. Thoát chương trình.\n"
                         "Lựa chọn của bạn: "
                         ))
    match decision:
        case 1:

            print("==== Báo cáo tồn kho ====")
            print(f"Laptop: {laptop} sản phẩm")
            print("Laptop: ",end= " ")
            for i in range(laptop):
                print("*",end = "")
            print()

            print(f"Điện thoại: {phone} sản phẩm")
            print("Điện thoại: ",end= " ")
            for i in range(phone):
                print("*",end = "")
            print()

            print(f"Máy tính bảng: {tablet} sản phẩm")
            print("Máy tính bảng: ",end= " ")
            for i in range(tablet):
                print("*",end = "")
            print()
            
        case 2:
            while True:
                is_correct = False
                choice = int(input("==== Lựa chọn sản phẩm ====\n"
                               "1. Laptop\n"
                               "2. Điện thoại\n"
                               "3. Máy tính bảng\n"
                               "0. Thoát\n"
                                "Lựa chọn của bạn: "
                               ))
            
                match choice:
                    case 1:
                        while is_correct==False:
                            quantity = input("Nhập số lượng bạn muốn thêm cho laptop: ").strip()
                            if quantity =="" or not quantity.isdigit():
                                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                            else:
                                amount = int(quantity)
                                if amount < 0:
                                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                                else:
                                    laptop += amount
                                    print("Thêm thành công sản phẩm laptop")
                                is_correct = True
        
                    case 2:
                        while is_correct==False:
                            quantity = input("Nhập số lượng bạn muốn thêm cho điện thoại: ").strip()
                            if quantity =="" or not quantity.isdigit():
                                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                            else:
                                amount = int(quantity)
                                if amount < 0:
                                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                                else:
                                    phone += amount
                                    print("Thêm thành công sản phẩm điện thoại")
                                is_correct = True

                    case 3:
                        while is_correct==False:
                            quantity = input("Nhập số lượng bạn muốn thêm cho máy tính bảng: ").strip()
                            if quantity =="" or not quantity.isdigit():
                                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                            else:
                                amount = int(quantity)
                                if amount < 0:
                                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                                else:
                                    tablet += amount
                                    print("Thêm thành công sản phẩm máy tính bảng")
                                is_correct = True
                    case 0:
                        print("Đang chuyển hướng tới menu chính")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ")

        case 3:
            while True:
                is_correct = False
                choice = int(input("==== Lựa chọn sản phẩm ====\n"
                               "1. Laptop\n"
                               "2. Điện thoại\n"
                               "3. Máy tính bảng\n"
                               "0. Thoát\n"
                                "Lựa chọn của bạn: "
                               ))
            
                match choice:

                    case 1:
                        while is_correct == False:
                            quantity = input("Nhập số lượng bạn muốn xuất kho cho laptop: ").strip()
                            if quantity =="" or not quantity.isdigit():
                                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                            else: 
                                is_correct = True
                                amount = int(quantity)
                                if amount < 0:
                                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                                else:
                        
                                    if amount > laptop:
                                        print("Không đủ hàng. Hủy giao dịch")
                                        break
                                    else:
                                        laptop -= amount
                                        print("Xuất kho thành công cho sản phẩm laptop")

                    case 2:
                        while is_correct == False:
                            quantity = input("Nhập số lượng bạn muốn xuất kho cho điện thoại: ").strip()
                            if quantity =="" or not quantity.isdigit():
                                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                            else: 
                                is_correct = True
                                amount = int(quantity)
                                if amount < 0:
                                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                                else:
                                    if amount > phone:
                                        print("Không đủ hàng. Hủy giao dịch")
                                        break
                                    else:
                                        phone -= amount
                                        print("Xuất kho thành công cho sản phẩm điện thoại")


                    case 3:
                        while is_correct == False:
                            quantity = input("Nhập số lượng bạn muốn xuất kho cho máy tính bảng: ").strip()
                            if quantity =="" or not quantity.isdigit():
                                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                            else: 
                                is_correct = True
                                amount = int(quantity)
                                if amount < 0:
                                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                                else:
                                    if amount > tablet:
                                        print("Không đủ hàng. Hủy giao dịch")
                                        break
                                    else:
                                        tablet -= amount
                                        print("Xuất kho thành công cho sản phẩm máy tính bảng")
                    case 0:
                        print("Đang chuyển hướng tới menu chính")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ")

        case 4:

            if laptop < 10:
                print(f"[CẢNH BÁO] Mặt hàng laptop sắp hết (Chỉ còn {laptop} sản phẩm)")
            elif phone < 10:
                print(f"[CẢNH BÁO] Mặt hàng điện thoại sắp hết (Chỉ còn {phone} sản phẩm)")
            elif tablet < 10:
                print(f"[CẢNH BÁO] Mặt hàng máy tính bảng sắp hết (Chỉ còn {tablet} sản phẩm)")
            else:
                print("Không có sản phẩm nào đang ở ngưỡng báo động")

        case 5:

            print("Cảm ơn đã sử dụng")
            break;
        
        case _:

            print("Lựa chọn không hợp lệ")