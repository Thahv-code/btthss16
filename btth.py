def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")

    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print(
        f"{'Mã Túi':<8} | {'Người Hiến':<20} | {'Nhóm Máu':<10} | {'Thể Tích':<10} | {'Ngày Hết Hạn'}"
    )
    print("-" * 75)

    total_volume = 0

    for item in inventory:
        data = item.split("-")

        if len(data) == 6:
            bag_id = data[0]
            donor_name = data[1]
            blood_type = data[2] + "-"
            volume = data[4]
            expiry_date = data[5]

        else:
            bag_id = data[0]
            donor_name = data[1]
            blood_type = data[2]
            volume = data[3]
            expiry_date = data[4]

        total_volume += int(volume)

        print(
            f"{bag_id:<8} | {donor_name:<20} | {blood_type:<10} | {volume + ' ml':<10} | {expiry_date}"
        )

    print("-" * 75)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    bag_id = input("Nhập mã túi máu mới: ").strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for item in inventory:
        data = item.split("-")

        if data[0] == bag_id:
            print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    donor_name = input("Nhập tên người hiến: ").strip().title()

    if donor_name == "":
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_blood_bag = "-".join([bag_id, donor_name, blood_type, volume, expiry_date])

    inventory.append(new_blood_bag)

    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print("\nSau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(new_blood_bag)


def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    found = False

    for index in range(len(inventory)):
        data = inventory[index].split("-")

        if data[0] == bag_id:
            new_expiry_date = input("Nhập ngày hết hạn mới: ").strip()

            if len(data) == 6:
                data[5] = new_expiry_date
            else:
                data[4] = new_expiry_date

            inventory[index] = "-".join(data)

            print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")
            found = True
            break

    if not found:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    found = False

    for index in range(len(inventory)):
        data = inventory[index].split("-")

        if data[0] == bag_id:
            inventory.pop(index)

            print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")
            found = True
            break

    if not found:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def main():
    blood_inventory = [
        "BL001-Nguyen Van A-O+-250-31/12/2026",
        "BL002-Tran Thi B-A--350-15/11/2026",
        "BL003-Le Van C-AB+-250-20/10/2026",
    ]

    while True:
        choice = input("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
========================================
Chọn chức năng (1-5):
""").strip()

        match choice:
            case "1":
                display_inventory(blood_inventory)

            case "2":
                add_blood_bag(blood_inventory)

            case "3":
                update_expiry(blood_inventory)

            case "4":
                remove_blood_bag(blood_inventory)

            case "5":
                print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break

            case _:
                print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()
