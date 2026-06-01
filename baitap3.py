# Dữ liệu ban đầu (State): Một list chứa các chuỗi (string) đại diện cho mã đơn hàng. Ban đầu: order_list = ["GE001", "GE002", "GE003"].
# Dữ liệu đầu vào (Input):
# Lựa chọn từ menu: Kiểu chuỗi (string) nhận từ bàn phím để tránh lỗi sập chương trình nếu người dùng nhập chữ cái thay vì số.
# Mã đơn hàng cần thêm/xóa: Kiểu chuỗi (string), có thể chứa khoảng trắng thừa hoặc chữ thường.

# Dữ liệu đầu ra (Output): Các thông báo trạng thái, danh sách đơn hàng được định dạng có số thứ tự (bắt đầu từ 1), hoặc thông báo lỗi tương ứng với từng chức năng trên Console.

# Khởi tạo danh sách đơn hàng ban đầu
order_list = ["GE001", "GE002", "GE003"]

# Vòng lặp chính duy trì hệ thống chạy liên tục cho đến khi thoát
while True:
    # Hiển thị Menu hệ thống
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    print("==================================================")
    
    # Nhận lựa chọn từ người dùng (dưới dạng chuỗi để tránh lỗi crash khi nhập chữ cái)
    user_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    # --- Chức năng 1: Hiển thị danh sách đơn hàng ---
    if user_choice == "1":
        # Kiểm tra nếu danh sách trống
        if not order_list:
            print("\n[THÔNG BÁO] Danh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")
            # Sử dụng enumerate để hiển thị số thứ tự bắt đầu từ 1
            for index, order_code in enumerate(order_list, start=1):
                print(f"{index}. {order_code}")
                
    # --- Chức năng 2: Thêm đơn hàng mới ---
    elif user_choice == "2":
        raw_order = input("Nhập mã đơn hàng mới: ")
        
        # Bẫy 1: Chuẩn hóa dữ liệu - Xóa khoảng trắng 2 đầu và chuyển sang chữ hoa
        clean_order = raw_order.strip().upper()
        
        # Kiểm tra chuỗi rỗng sau khi xóa khoảng trắng
        if clean_order == "":
            print("[LỖI] Mã đơn hàng không được để trống!")
        else:
            order_list.append(clean_order)
            print(f"[THÀNH CÔNG] Đã thêm mã đơn hàng: {clean_order}")
            
    # --- Chức năng 3: Xóa đơn hàng theo mã ---
    elif user_choice == "3":
        raw_cancel_order = input("Nhập mã đơn hàng cần xóa: ")
        
        # Bẫy 1: Chuẩn hóa dữ liệu đầu vào cho việc tìm kiếm chính xác
        clean_cancel_order = raw_cancel_order.strip().upper()
        
        # Bẫy 2: Kiểm tra sự tồn tại của đơn hàng trước khi xóa
        if clean_cancel_order in order_list:
            order_list.remove(clean_cancel_order)
            print(f"[THÀNH CÔNG] Đã xóa đơn hàng: {clean_cancel_order}")
        else:
            print(f"[THẤT BẠI] Không tìm thấy mã đơn hàng cần xóa!")
            
    # --- Chức năng 4: Thoát chương trình ---
    elif user_choice == "4":
        print("\nThoát chương trình. Cảm ơn bạn đã sử dụng hệ thống!")
        break  # Kết thúc vòng lặp while True, dừng chương trình
        
    # --- Bẫy 3: Người dùng nhập sai lựa chọn menu (ký tự lạ, số ngoài khoảng 1-4) ---
    else:
        print("[LỖI] Lựa chọn không hợp lệ, vui lòng nhập lại!")
    
    