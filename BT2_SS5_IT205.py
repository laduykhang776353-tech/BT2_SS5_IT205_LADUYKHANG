branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

# tổng toàn bộ hệ thống
total_students = 0

for branch in range(1, branch_count + 1):  # duyệt giá trị của branch từ 1 đến branch_count + 1 (vd: 1 đến 3 +1 => 1 đến 4)
    print (f'\nChi nhánh {branch}')        # in ra màn hình "chi nhánh branch"

    total_branch = 0
    for classroom in range(1, class_count + 1):    # duyệt giá trị classroom từ 1 đến class_count + 1
        
        # Nhập số học viên lớp classroom
        student_count = int(input(f'Nhập số học viên lớp {classroom}: '))
        # Cộng cho từng chi nhánh
        total_branch += student_count
        # tính tổng số học viên của cả 3 chi nhánh 
        # total_students += student_count
    

    print(f'Chi nhánh {branch}: {total_branch} học viên')

# Yêu cầu: tính tổng của từng chi nhánh 1 
# vì mỗi chi nhánh cần phải có 1 cái tổng riêng để chứa kết quả tổng đó 
# Còn total_students sẽ cộng dồn tất cả các giá trị trong chi nhánh nên kết quả của chi nhánh 2 và 3 đều sai
# đoạn code trên đã sửa lại và chạy đúng theo yêu cầu
