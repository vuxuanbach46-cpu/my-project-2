# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee['employee_id']

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary "] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)


# employee gồm key : status , department , full_name , employee_id
# employee_id = employee[0] dòng này gây lỗi vì dict không truy cập phần tử theo index mà theo key 
# full_name = employee["name"] gây lỗi vì sai tên key . key name không tồn tại trong dict . key đúng phải là full_name
# employee["employee_status"] = "official" chưa cập cập nhật đúng vì sai tên key tên key đúng phải là status\
# employee.append("base_salary", 15000000) dòng này gẫy lỗi vì dict k có append 
# del employee["team"] dòng này gây lỗi vì sai tên key . key đúng phải là department