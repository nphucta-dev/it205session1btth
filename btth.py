import random

print("--- HỆ THỐNG TIẾP NHẬN & CHUẨN HÓA DỮ LIỆU BỆNH NHÂN ---")

# 1. Nhập thông tin bệnh nhân từ bàn phím qua Console
name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
year_of_birth_raw = input("Nhập năm sinh: ")
phone = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptom = input("Nhập triệu chứng ban đầu: ")
cost_raw = input("Nhập chi phí khám: ")

# 2. Xử lý và chuẩn hóa dữ liệu (Ép kiểu dữ liệu đúng yêu cầu)
year_of_birth = int(year_of_birth_raw)  # Năm sinh -> kiểu int
cost = float(cost_raw)                  # Chi phí khám -> kiểu float
# Các trường còn lại giữ nguyên kiểu chuỗi (str)

# 3. Tạo mã bệnh nhân tự động theo quy tắc: BN + Năm sinh + 3 số ngẫu nhiên
random_num = random.randint(100, 999)   # Sinh 3 chữ số ngẫu nhiên từ 100 đến 999
patient_id = f"BN{year_of_birth}{random_num}"

# 4 & 5. Kiểm tra kiểu dữ liệu và hiển thị dưới dạng "THẺ BỆNH NHÂN"
print("\n--- THẺ BỆNH NHÂN ---")
print(f"Mã BN        : {patient_id}")
print(f"Tên          : {name} ({type(name).__name__})")
print(f"Giới tính    : {gender} ({type(gender).__name__})")
print(f"Năm sinh     : {year_of_birth} ({type(year_of_birth).__name__})")
print(f"Số điện thoại: {phone} ({type(phone).__name__})")
print(f"Email        : {email} ({type(email).__name__})")
print(f"Triệu chứng  : {symptom} ({type(symptom).__name__})")
print(f"Chi phí khám : {cost} ({type(cost).__name__})")