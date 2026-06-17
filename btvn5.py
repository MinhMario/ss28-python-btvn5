from abc import ABC, abstractmethod


# ==================== BASE CLASSES ====================

class Companion(ABC):
    def __init__(self, name, level=1):
        self.name = name
        self.level = level

    @abstractmethod
    def unleash_skill(self):
        pass


class Pet(Companion):
    def __init__(self, name, bonus_atk, level=1):
        super().__init__(name, level)
        self.bonus_atk = bonus_atk

    def unleash_skill(self):
        print(f">> {self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")
        return Pet(
            name      = self.name + " " + other.name,
            bonus_atk = self.bonus_atk + other.bonus_atk,
            level     = self.level + 1
        )


class Mount(Companion):
    def __init__(self, name, bonus_speed, level=1):
        super().__init__(name, level)
        self.bonus_speed = bonus_speed

    def unleash_skill(self):
        print(f">> {self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")
        return Mount(
            name        = self.name + " " + other.name,
            bonus_speed = self.bonus_speed + other.bonus_speed,
            level       = self.level + 1
        )


class Dragon(Pet, Mount):
    def __init__(self, name, bonus_atk, bonus_speed, level=1):
        Companion.__init__(self, name, level)   # Khởi tạo name, level
        Pet.__init__(self, name, bonus_atk, level)     # Khởi tạo bonus_atk
        Mount.__init__(self, name, bonus_speed, level) # Khởi tạo bonus_speed

    def unleash_skill(self):
        print(f">> {self.name} thị uy:")
        print(f"   - Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")
        print(f"   - Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")
        return Dragon(
            name        = self.name + " " + other.name,
            bonus_atk   = self.bonus_atk + other.bonus_atk,
            bonus_speed = self.bonus_speed + other.bonus_speed,
            level       = self.level + 1
        )


# ==================== HELPER ====================

def input_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Giá trị phải lớn hơn 0!")
            else:
                return value
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")


def get_type_label(companion):
    match type(companion).__name__:
        case "Pet":    return "Pet"
        case "Mount":  return "Mount"
        case "Dragon": return "Dragon"


# ==================== CHỨC NĂNG ====================

def view_companions(companions):
    print("\n--- ĐỘI HÌNH SINH VẬT ---")
    if not companions:
        print("Đội hình trống. Hãy triệu hồi sinh vật!")
        return
    for i, c in enumerate(companions, 1):
        label = get_type_label(c)
        match label:
            case "Pet":
                print(f"{i}. [Pet] {c.name} | Cấp: {c.level} | Atk: +{c.bonus_atk}")
            case "Mount":
                print(f"{i}. [Mount] {c.name} | Cấp: {c.level} | Speed: +{c.bonus_speed}")
            case "Dragon":
                print(f"{i}. [Dragon] {c.name} | Cấp: {c.level} | Atk: +{c.bonus_atk} | Speed: +{c.bonus_speed}")


def summon_pet(companions):
    print("\n--- TRIỆU HỒI THÚ CƯNG ---")
    name      = input("Nhập tên thú cưng: ").strip()
    bonus_atk = input_positive_int("Nhập bonus ATK: ")
    companions.append(Pet(name, bonus_atk))
    print(f">> Triệu hồi [{name}] thành công! | Atk: +{bonus_atk}")


def summon_mount(companions):
    print("\n--- TRIỆU HỒI THÚ CƯỠI ---")
    name        = input("Nhập tên thú cưỡi: ").strip()
    bonus_speed = input_positive_int("Nhập bonus Speed: ")
    companions.append(Mount(name, bonus_speed))
    print(f">> Triệu hồi [{name}] thành công! | Speed: +{bonus_speed}")


def summon_dragon(companions):
    print("\n--- TRIỆU HỒI RỒNG ---")
    name        = input("Nhập tên rồng: ").strip()
    bonus_atk   = input_positive_int("Nhập bonus ATK: ")
    bonus_speed = input_positive_int("Nhập bonus Speed: ")
    companions.append(Dragon(name, bonus_atk, bonus_speed))
    print(f">> Triệu hồi [{name}] thành công! | Atk: +{bonus_atk} | Speed: +{bonus_speed}")


def breed_companions(companions):
    print("\n--- LAI TẠO SINH VẬT ---")
    if len(companions) < 2:
        print("Cần ít nhất 2 sinh vật để lai tạo!")
        return

    view_companions(companions)

    try:
        idx1 = int(input("Chọn sinh vật 1 (số thứ tự): ")) - 1
        idx2 = int(input("Chọn sinh vật 2 (số thứ tự): ")) - 1
    except ValueError:
        print("Vui lòng nhập số hợp lệ!")
        return

    if idx1 < 0 or idx1 >= len(companions) or idx2 < 0 or idx2 >= len(companions):
        print("Số thứ tự không hợp lệ!")
        return
    if idx1 == idx2:
        print("Phải chọn 2 sinh vật khác nhau!")
        return

    try:
        new_companion = companions[idx1] + companions[idx2]
    except TypeError as e:
        print(f"Lỗi: {e}")
        return

    companions.append(new_companion)
    label = get_type_label(new_companion)

    print(f">> Lai tạo thành công! Nhận được: {new_companion.name} (Cấp {new_companion.level})")
    match label:
        case "Pet":
            print(f"   Atk: +{new_companion.bonus_atk}")
        case "Mount":
            print(f"   Speed: +{new_companion.bonus_speed}")
        case "Dragon":
            print(f"   Atk: +{new_companion.bonus_atk} | Speed: +{new_companion.bonus_speed}")


def battle(companions):
    print("\n--- XUẤT CHIẾN ---")
    if not companions:
        print("Đội hình trống, không thể xuất chiến!")
        return
    for c in companions:
        c.unleash_skill()


# ==================== MAIN ====================

def main():
    companions = [
        Pet("Sói Trắng", 50),
        Mount("Hắc Mã", 20),
        Dragon("Rồng Lửa", 500, 200),
    ]

    while True:
        print("\n===== HỆ THỐNG ĐỒNG HÀNH =====")
        print("1. Xem đội hình sinh vật")
        print("2. Triệu hồi Thú cưng (Pet)")
        print("3. Triệu hồi Thú cưỡi (Mount)")
        print("4. Triệu hồi Rồng (Dragon)")
        print("5. Lai tạo sinh vật")
        print("6. Xuất chiến")
        print("7. Thoát")
        print("================================")

        choice = input("Chọn chức năng: ").strip()

        match choice:
            case "1": view_companions(companions)
            case "2": summon_pet(companions)
            case "3": summon_mount(companions)
            case "4": summon_dragon(companions)
            case "5": breed_companions(companions)
            case "6": battle(companions)
            case "7":
                print("Thoát game. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()