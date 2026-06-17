from abc import ABC, abstractmethod

class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level
        super().__init__()

    @abstractmethod
    def unleash_skill(self):
        pass

    @abstractmethod
    def display_info(self):
        pass

class Pet(Companion):
    def __init__(self, name, bonus_atk, level=1, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(f"Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")

    def display_info(self):
        return (
            f"[Pet] {self.name} | "
            f"Cấp: {self.level} | "
            f"Atk: +{self.bonus_atk}"
        )

    def __add__(self, other):
        if not isinstance(other, Pet) or type(self) != type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")

        return type(self)(
            name=f"{self.name} {other.name}",
            level=max(self.level, other.level) + 1,
            bonus_atk=self.bonus_atk + other.bonus_atk
        )

class Mount(Companion):
    def __init__(self, name, bonus_speed, level=1, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(
            f">> {self.name} hí vang: "
            f"Tăng tốc độ di chuyển thêm "
            f"{self.bonus_speed} điểm!"
        )

    def display_info(self):
        return (
            f"[Mount] {self.name} | "
            f"Cấp: {self.level} | "
            f"Speed: +{self.bonus_speed}"
        )

    def __add__(self, other):
        if not isinstance(other, Mount) or type(self) != type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")

        return type(self)(
            name=f"{self.name} {other.name}",
            level=max(self.level, other.level) + 1,
            bonus_speed=self.bonus_speed + other.bonus_speed
        )

class Dragon(Pet, Mount):
    def __init__(
        self,
        name,
        bonus_atk,
        bonus_speed,
        level=1
    ):
        super().__init__(
            name=name,
            level=level,
            bonus_atk=bonus_atk,
            bonus_speed=bonus_speed
        )

    def unleash_skill(self):
        print(f">> {self.name} thị uy:")

        Pet.unleash_skill(self)
        Mount.unleash_skill(self)

    def display_info(self):
        return (
            f"[Dragon] {self.name} | "
            f"Cấp: {self.level} | "
            f"Atk: +{self.bonus_atk} | "
            f"Speed: +{self.bonus_speed}"
        )

    def __add__(self, other):
        if not isinstance(other, Dragon):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")

        return Dragon(
            name=f"{self.name} {other.name}",
            level=max(self.level, other.level) + 1,
            bonus_atk=self.bonus_atk + other.bonus_atk,
            bonus_speed=self.bonus_speed + other.bonus_speed
        )

active_companions = []

def show_companions():
    print("\n--- ĐỘI HÌNH HIỆN TẠI ---")
    if not active_companions:
        print("Chưa có sinh vật nào!")
        return
    for i, companion in enumerate(active_companions,start=1):
        print(f"{i}. {companion.display_info()}")

def summon_pet():
    name = input("Tên Pet: ").strip()
    atk = int(input("Bonus Atk: "))

    active_companions.append(Pet(name, atk))

    print("Triệu hồi thành công!")


def summon_mount():
    name = input("Tên Mount: ").strip()

    speed = int(input("Bonus Speed: "))

    active_companions.append(Mount(name, speed))

    print("Triệu hồi thành công!")

def summon_dragon():
    name = input("Tên Dragon: ").strip()

    atk = int(input("Bonus Atk: "))

    speed = int(input("Bonus Speed: "))

    active_companions.append(Dragon(name, atk, speed))

    print("Triệu hồi thành công!")

def breed_companion():
    if len(active_companions) < 2:
        print("Không đủ sinh vật!")
        return

    show_companions()

    try:
        i1 = int(input("Chọn sinh vật 1: ")) - 1
        i2 = int(input("Chọn sinh vật 2: ")) - 1

        new_beast = (active_companions[i1] + active_companions[i2])

        active_companions.append(new_beast)

        print(
            f"\n>> Lai tạo thành công!"
            f"\nNhận được: "
            f"{new_beast.display_info()}"
        )

    except TypeError as e:
        print("Lỗi:", e)

    except Exception:
        print("Dữ liệu không hợp lệ!")

def battle_mode():
    print("\n=== XUẤT CHIẾN ===")

    for companion in active_companions:
        companion.unleash_skill()

def main():
    while True:
        print("\n===== COMPANION SYSTEM =====")
        print("1. Xem đội hình")
        print("2. Triệu hồi Pet")
        print("3. Triệu hồi Mount")
        print("4. Triệu hồi Dragon")
        print("5. Lai tạo")
        print("6. Xuất chiến")
        print("0. Thoát")
        choice = input("Chọn: ")
        if choice == "1":
            show_companions()
        elif choice == "2":
            summon_pet()
        elif choice == "3":
            summon_mount()
        elif choice == "4":
            summon_dragon()
        elif choice == "5":
            breed_companion()
        elif choice == "6":
            battle_mode()
        elif choice == "0":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ!")

main()