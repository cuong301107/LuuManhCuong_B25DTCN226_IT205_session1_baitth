
print(" KIOSK KHAI BÁO TỰ PHỤC VỤ - BỆNH VIỆN ĐA KHOA SỨC KHỎE VÀNG")
print("---------------------------------------------------------------")
print("Xin chào! Quý bệnh nhân vui lòng nhập thông tin theo hướng dẫn.")
print("Lưu ý: Hãy đọc kỹ ví dụ trong ngoặc để nhập đúng định dạng.\n")

# in4
patient_name = input("1) Nhập HỌ VÀ TÊN đầy đủ của bạn (ví dụ: Nguyen Van A): ")
patient_id = input("2) Nhập MÃ BỆNH NHÂN nội bộ (ví dụ: BN1024, BN0001): ")
# Chỉ số sinh hiệu
body_temperature_input = input(
    "3) Nhập NHIỆT ĐỘ CƠ THỂ hiện tại, dùng dấu chấm cho số thập phân "
    "(ví dụ: 36.8): ")

heart_rate_input = input(
    "4) Nhập NHỊP TIM (số nhịp mỗi phút), chỉ nhập số nguyên "
    "(ví dụ: 75): ")
body_weight_input = input(
    "5) Nhập CÂN NẶNG (kg), dùng dấu chấm nếu có lẻ "
    "(ví dụ: 65.5): ")
body_height_input = input(
    "6) Nhập CHIỀU CAO (cm), có thể nhập số nguyên hoặc thập phân "
    "(ví dụ: 170 hoặc 170.5): ")
# ------------------ KHỐI XỬ LÝ ÉP KIỂU ------------------
# Ở đây ta giả định người dùng đã nhập đúng định dạng nhờ prompt rõ ràng.
# Nếu cần chống crash mạnh hơn, có thể thêm try/except và vòng lặp nhập lại.

body_temperature = float(body_temperature_input)
heart_rate = int(heart_rate_input)
body_weight = float(body_weight_input)
body_height = float(body_height_input)

print("\n------------------- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---------------")
print(f"Họ và tên bệnh nhân : {patient_name}")
print(f"Mã bệnh nhân        : {patient_id}")
print("------------------------------------------------------------")
print("CHỈ SỐ SINH HIỆU:")
print(f"- Nhiệt độ cơ thể   : {body_temperature} °C")
print(f"- Nhịp tim           : {heart_rate} nhịp/phút")
print(f"- Cân nặng           : {body_weight} kg")
print(f"- Chiều cao          : {body_height} cm")
print("------------------------------------------------------------")
print("Trạng thái: TIẾP NHẬN THÀNH CÔNG - VUI LÒNG CHỜ GỌI TÊN.")

print("------------------ SYSTEM LOG - DATA TYPES ----------------")
print(f"patient_name      -> {type(patient_name)}")
print(f"patient_id        -> {type(patient_id)}")
print(f"body_temperature  -> {type(body_temperature)}")
print(f"heart_rate        -> {type(heart_rate)}")
print(f"body_weight       -> {type(body_weight)}")
print(f"body_height       -> {type(body_height)}")
