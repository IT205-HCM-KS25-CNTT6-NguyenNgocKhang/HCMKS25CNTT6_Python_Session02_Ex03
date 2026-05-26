'''
    Phân tích Input/Output:
        Input:
            - Họ và tên bệnh nhân (str).
            - Tuổi bệnh nhân (int).
        Output:
        Đầu ra (Output):
            - Phiếu khám bệnh điện tử gồm: Tên, Tuổi, Kết quả phân luồng.
            - Hoặc thông báo lỗi nếu dữ liệu không hợp lệ.
    Giải pháp:
        Kiểm tra dữ liệu đầu vào trước khi phân luồng:
            - Nếu tên bị bỏ trống hoặc chỉ toàn khoảng trắng → báo lỗi.
            - Nếu tuổi < 0 hoặc > 150 → báo lỗi.
        Nếu dữ liệu hợp lệ → áp dụng cấu trúc if-elif-else để phân loại:
            - Tuổi < 6 → Ưu tiên bệnh nhi.
            - Tuổi ≥ 80 → Ưu tiên người cao tuổi.
            - Tuổi từ 6 đến 79 → Khám thường.
    Pseudocode:
        Nhập tên
        Nhập tuổi

        Nếu tên rỗng hoặc chỉ toàn khoảng trắng:
            In "LỖI: Tên không hợp lệ..."
            Kết thúc

        Nếu tuổi < 0 hoặc tuổi > 150:
            In "LỖI: Tuổi nằm ngoài phạm vi..."
            Kết thúc

        Nếu tuổi < 6:
            Phân loại = "ƯU TIÊN: Bệnh nhi..."
        Ngược lại nếu tuổi >= 80:
            Phân loại = "ƯU TIÊN: Người cao tuổi..."
        Ngược lại:
            Phân loại = "KHÁM THƯỜNG..."

        In Phiếu khám bệnh: Tên, Tuổi, Phân loại

'''

# Triển khai code
print("---- HỆ THỐNG KHỞI TẠO & PHÂN LUỒNG BỆNH ÁN SỐ ----")

# Nhập dữ liệu
patient_name = input("Nhập họ và tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))

# Kiểm tra dữ liệu rác
if patient_name == "":
    print("LỖI: Tên không hợp lệ (bỏ trống hoặc chỉ toàn khoảng trắng)!")
    exit()

if patient_age < 0 or patient_age > 150:
    print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

# Phân luồng bệnh nhân
if patient_age < 6:
    classification = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif patient_age >= 80:
    classification = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else:
    classification = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

# In phiếu khám bệnh điện tử
print("\n---- PHIẾU KHÁM BỆNH ĐIỆN TỬ ----")
print(f"Họ và tên: {patient_name}")
print(f"Tuổi: {patient_age}")
print(f"Kết quả phân luồng: {classification}")
