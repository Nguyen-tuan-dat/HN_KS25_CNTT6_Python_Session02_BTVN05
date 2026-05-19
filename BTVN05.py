# | Tên biến (snake_case) |                                              Câu hỏi input() | Kiểu dữ liệu |
# | --------------------- | -----------------------------------------------------------: | ------------ |
# | `patient_name`        |           `Nhập họ và tên bệnh nhân (Ví dụ: Nguyen Van A): ` | `str`        |
# | `patient_age`         |                          `Nhập tuổi bệnh nhân (Ví dụ: 25): ` | `int`        |
# | `spo2_level`          |          `Nhập nồng độ oxy trong máu SpO2 (%) (Ví dụ: 97): ` | `int`        |
# | `heart_rate`          |                    `Nhập nhịp tim (nhịp/phút) (Ví dụ: 75): ` | `int`        |
# | `has_insurance`       | `Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ` | `str`        |

# Bắt đầu chương trình

# Hiển thị tiêu đề Kiosk Phân Luồng Tự Phục Vụ

# Nhập:
#     patient_name
#     patient_age
#     spo2_level
#     heart_rate
#     has_insurance

# Kiểm tra phân luồng y khoa:

# Nếu spo2_level < 90 hoặc heart_rate > 120
#     triage_level = "BÁO ĐỘNG ĐỎ - CẤP CỨU KHẨN"

# Ngược lại nếu:
#     (90 <= spo2_level <=95)
#     hoặc
#     (100 <= heart_rate <=120)

#     triage_level = "BÁO ĐỘNG VÀNG - THEO DÕI SÁT"

# Ngược lại:
#     triage_level = "XANH - KHÁM THƯỜNG"

# Thiết lập:
# base_fee = 500000

# Nếu tuổi < 6 hoặc tuổi >=80
#     hospital_fee = 0

# Ngược lại nếu có BHYT
#     hospital_fee = base_fee * 0.5

# Ngược lại
#     hospital_fee = base_fee

# In Phiếu Khám Bệnh Điện Tử

# In Log hệ thống:
#     tên biến + type()

# Kết thúc chương trình



print("========== KIOSK PHAN LUONG TU PHUC VU ==========")

patient_name = input(
    "Nhập họ và tên bệnh nhân (Ví dụ: Nguyen Van A): "
)

patient_age = int(input(
    "Nhập tuổi bệnh nhân (Ví dụ: 25): "
))

spo2_level = int(input(
    "Nhập nồng độ oxy trong máu SpO2 (%) (Ví dụ: 97): "
))

heart_rate = int(input(
    "Nhập nhịp tim (nhịp/phút) (Ví dụ: 75): "
))

has_insurance = input(
    "Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): "
).lower()



if spo2_level < 90 or heart_rate > 120:
    triage_level = "BÁO ĐỘNG ĐỎ - CẤP CỨU KHẨN"

elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_level = "BÁO ĐỘNG VÀNG - THEO DÕI SÁT"

else:
    triage_level = "XANH - KHÁM THƯỜNG"



base_fee = 500000

if patient_age < 6 or patient_age >= 80:
    hospital_fee = 0

elif has_insurance == "yes":
    hospital_fee = base_fee * 0.5

else:
    hospital_fee = base_fee



print("\n")
print("========== PHIEU KHAM BENH DIEN TU ==========")

print(f"Ho ten benh nhan : {patient_name}")
print(f"Tuoi             : {patient_age}")
print(f"SpO2             : {spo2_level}%")
print(f"Nhip tim         : {heart_rate} nhip/phut")
print(f"BHYT             : {has_insurance}")

print("----------------------------------------------")
print(f"PHAN LUONG       : {triage_level}")
print(f"TAM UNG VIEN PHI : {int(hospital_fee):,} VND")



print("\n")
print("========== SYSTEM LOG ==========")

print(
    f"patient_name : {type(patient_name)}"
)

print(
    f"patient_age : {type(patient_age)}"
)

print(
    f"spo2_level : {type(spo2_level)}"
)

print(
    f"heart_rate : {type(heart_rate)}"
)

print(
    f"has_insurance : {type(has_insurance)}"
)

print(
    f"triage_level : {type(triage_level)}"
)

print(
    f"hospital_fee : {type(hospital_fee)}"
)