# Dữ liệu gốc ban đầu
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n" + "="*10 + " HỆ THỐNG QUẢN LÝ NHÂN SỰ " + "="*10)
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("="*46)

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice not in ["1", "2", "3", "4"]:
        print("-> Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == "1":
        print("\n--- CHUỖI DỮ LIỆU GỐC ---")
        print(raw_data)

    elif choice == "2":
        print("\n--- BÁO CÁO NHÂN SỰ ĐÃ CHUẨN HÓA ---")
        print(f"{'Mã NV':<12} | {'Họ và Tên':<20} | {'Số Điện Thoại':<15} | {'Phòng Ban':<10}")
        print("-" * 67)

        raw_employees = raw_data.split("|")
        
        for raw_emp in raw_employees:

            info = raw_emp.split(";")

            emp_id = info[0].strip().upper()
            emp_name = info[1].strip().title()
            emp_dept = info[3].strip().upper()
            
            raw_phone = info[2].strip()
            clean_phone = raw_phone.replace("-", "")
            
            if clean_phone.isdigit():
                emp_phone = "******" + clean_phone[6:]
            else:
                emp_phone = "Invalid Format"

            print(f"{emp_id:<12} | {emp_name:<20} | {emp_phone:<15} | {emp_dept:<10}")

    elif choice == "3":
        print("\n--- TÌM KIẾM NHÂN VIÊN ---")
        search_id = input("Nhập mã nhân viên cần tìm: ")

        search_id_clean = search_id.strip().upper()

        is_found = False #Biến cờ
        
        raw_employees = raw_data.split("|")
        for raw_emp in raw_employees:
            info = raw_emp.split(";")
            
            current_id = info[0].strip().upper()
            
            if current_id == search_id_clean:
                emp_name = info[1].strip().title()
                emp_dept = info[3].strip().upper()
                
                raw_phone = info[2].strip().replace("-", "")
                if raw_phone.isdigit():
                    emp_phone = "******" + raw_phone[6:]
                else:
                    emp_phone = "Invalid Format"
                
                # Hiển thị kết quả tìm kiếm
                print("\n[Kết quả tìm thấy]")
                print(f" Mã nhân viên: {current_id}")
                print(f" Họ và tên   : {emp_name}")
                print(f" Số điện thoại: {emp_phone}")
                print(f" Phòng ban   : {emp_dept}")
                
                is_found = True
                break 
                
        if not is_found:
            print("-> Không tìm thấy nhân viên")

    elif choice == "4":
        print("\nThoát chương trình. Tạm biệt!")
        break


# Khởi tạo dữ liệu gốc raw_data
# Vòng lặp vô hạn (While True):
#     Hiển thị MENU 4 chức năng
#     Nhập lựa chọn từ người dùng (user_input)
    
#     NẾU user_input không thuộc ["1", "2", "3", "4"]:
#         In "Lựa chọn không hợp lệ, vui lòng nhập lại!"
#         Tiếp tục vòng lặp (continue)
        
#     NẾU user_input == "1":
#         In chuỗi raw_data ra màn hình
        
#     NẾU user_input == "2":
#         Tách raw_data bằng '|' thành danh sách các chuỗi nhân viên thô
#         In tiêu đề bảng (ID, Họ tên, Số điện thoại, Phòng ban)
#         Duyệt qua từng nhân viên thô:
#             Tách bằng ';' thành 4 phần: id, name, phone, department
#             Xóa khoảng trắng thừa từng phần (.strip())
#             Chuẩn hóa: id -> upper(), name -> title(), dept -> upper()
#             Xử lý phone: xóa dấu '-', kiểm tra .isdigit()
#                 Nếu đúng: phone = "******" + phone[6:]
#                 Nếu sai: phone = "Invalid Format"
#             In dòng dữ liệu đã chuẩn hóa theo định dạng f-string căn lề
            
#     NẾU user_input == "3":
#         Nhập search_id từ bàn phím
#         Chuẩn hóa search_id: .strip().upper()
#         Đặt biến cờ is_found = False
        
#         Tách và duyệt qua dữ liệu (tương tự chức năng 2) để tìm kiếm:
#             Nếu id_sau_chuẩn_hóa == search_id:
#                 In thông tin nhân viên tìm thấy
#                 is_found = True
#                 Thoát vòng lặp tìm kiếm
#         Nếu không is_found:
#             In "Không tìm thấy nhân viên"
            
#     NẾU user_input == "4":
#         In "Thoát chương trình"
#         Bẻ gãy vòng lặp chính (break)