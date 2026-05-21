# Input:
    # num_branches (int)
    # num_attendees (int)
# Output:
    # Các chuỗi văn bản thông báo trạng thái của lớp học, hoặc các cảnh báo lỗi nếu rơi vào bẫy dữ liệu.

# Giải pháp
# Vòng lặp ngoài: Dùng for để duyệt qua từng chi nhánh.
# Vòng lặp trong: Dùng for lặp đúng 2 lần vì mỗi chi nhánh cố định có 2 lớp.

# Luồng
# NHẬP num_branches
    
#     VÒNG LẶP branch TỪ 1 ĐẾN num_branches:
#         IN "Chi nhánh []:"
        
#         VÒNG LẶP class_num TỪ 1 ĐẾN 2:
#             VÒNG LẶP KIỂM TRA:
#                 NHẬP num_attendees
                
#                 NẾU num_attendees < 0:
#                     IN "Số học viên không hợp lệ. Vui lòng nhập lại."
#                 NGƯỢC LẠI:
#                     THOÁT VÒNG LẶP KIỂM TRA (break)
            
#             NẾU num_attendees == 0:
#                 IN "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
#                 BỎ QUA VÒNG LẶP HIỆN TẠI (continue)
                
#             NẾU num_attendees >= 20:
#                 IN "Chi nhánh [] - Lớp []: Lớp học ổn định"
#             NGƯỢC LẠI:
#                 IN "Chi nhánh [] - Lớp []: Lớp cần được nhắc nhở theo dõi"

# Code
num_branches = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, num_branches + 1):
    print(f"\nChi nhánh {branch}:")
    
    for class_num in range(1, 3):
        
        while True:
            num_attendees = int(input(f"Nhập số học viên đi học của lớp {class_num}: "))
            
            if num_attendees < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break
                
        if num_attendees == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue 
        if num_attendees >= 20:
            print(f"Chi nhánh {branch} - Lớp {class_num}: Lớp học ổn định")
        else:
            print(f"Chi nhánh {branch} - Lớp {class_num}: Lớp cần được nhắc nhở theo dõi")