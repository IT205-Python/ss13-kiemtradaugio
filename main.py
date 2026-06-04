employees = []

choice = 0
while choice != 4:
    print("""
    ======================================
    +          Quản lí nhân sự           +
    ======================================
    [1] Thêm nhân viên mới
    [2] Danh sách nhân viên
    [3] Xóa nhân viên khỏi hệ thống
    [4] Thoát chương trình
    ======================================
    """)
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))
    if choice == 1:
        is_corrected = False
        while not is_corrected:
            current_id = 101
            new_id = current_id +1
            new_name = input("Nhập tên nhân viên mới: ").strip()
            new_salary = float(input("Nhập lương của nhân viên: "))
            if new_name == "":
                print("Tên không được để trống!")
                continue
            elif new_salary <= 0:
                print("Lương không hợp lệ")
                continue
            else:
                employees.append({'id': new_id, 'name': new_name, 'salary': new_salary})
                print("Thêm nhân viên thành công!!")
                is_corrected = True
    if choice == 2:
        if len(employees) == 0:
            print("Danh sách rỗng!")
        else:
            print("""
===================================================
+               Danh sách nhân viên               +
===================================================
""")
            for item in employees:
                print(f"ID: {item['id']:<5} | Tên: {item['name']:<12} | Lương: {item['salary']:<15}")
    if choice == 3:
        idx = int(input("Nhập id nhân viên cần xóa: "))
        found = -1
        for i in range(len(employees)):
            if employees[i]['id'] == idx:
                found = i
                break
        if found != -1:
            employees.pop(found)
            print("Xóa nhân viên thành công!")
        else:
            print("Không tìm thấy nhân viên!")
    if choice == 4:
        print("Cảm ơn bạn đã sử dụng chương trình!!!")
        break

    



            
                
    