# Danh sách bệnh nhân ban đầu
patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


# ==================== HÀM PHỤ TRỢ ====================

def validate_gender(gender_input):
    gender = gender_input.strip().lower()
    return gender == "nam" or gender == "nu"


def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == patient_id:
            return i
    return -1


# ==================== CHỨC NĂNG CHÍNH ====================

def display_patients(patient_list):
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    for i in range(len(patient_list)):
        p = patient_list[i]
        print(f"{i + 1}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")


def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    # Nhập và kiểm tra mã bệnh nhân
    ma_bn = input("Nhập mã bệnh nhân: ").strip().upper()
    if ma_bn == "":
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(patient_list, ma_bn) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    # Nhập và kiểm tra tên bệnh nhân
    ten_bn = input("Nhập tên bệnh nhân: ").strip().title()
    if ten_bn == "":
        print("Tên bệnh nhân không được để trống!")
        return

    # Nhập và kiểm tra giới tính (lặp đến khi hợp lệ)
    while True:
        gioi_tinh = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(gioi_tinh):
            gioi_tinh = gioi_tinh.strip().title()
            break
        else:
            print("Giới tính không hợp lệ, vui lòng nhập lại!")

    # Nhập chẩn đoán bệnh
    chan_doan = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    # Thêm bệnh nhân mới vào danh sách
    patient_list.append([ma_bn, ten_bn, gioi_tinh, chan_doan])
    print("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    # Nhập và kiểm tra mã bệnh nhân
    ma_bn = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if ma_bn == "":
        print("Mã bệnh nhân không được để trống!")
        return

    # Tìm bệnh nhân theo mã
    index = find_patient_index(patient_list, ma_bn)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {ma_bn}!")
        return

    # Hiển thị thông tin hiện tại
    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    # Nhập và kiểm tra chẩn đoán mới
    chan_doan_moi = input("Nhập chẩn đoán mới: ").strip().capitalize()
    if chan_doan_moi == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    # Cập nhật chẩn đoán tại index 3 của list con
    patient_list[index][3] = chan_doan_moi
    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    # Nhập và kiểm tra từ khóa
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    # Tìm kiếm không phân biệt hoa/thường
    results = []
    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            results.append(patient)

    # Hiển thị kết quả
    print("Kết quả tìm kiếm:")
    if len(results) == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        for i in range(len(results)):
            p = results[i]
            print(f"{i + 1}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")

    print(f"\nCó tổng cộng {len(results)} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")


# ==================== VÒNG LẶP CHÍNH ====================

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================""")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    match choice:
        case "1":
            display_patients(patients)
        case "2":
            add_patient(patients)
        case "3":
            update_diagnosis(patients)
        case "4":
            search_by_disease(patients)
        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5!")