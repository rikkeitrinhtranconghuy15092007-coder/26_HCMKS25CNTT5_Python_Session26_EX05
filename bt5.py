from abc import ABC, abstractmethod

# ==========================================
# 1. ĐỊNH NGHĨA KIẾN TRÚC LỚP (OOP CORES)
# ==========================================

class Companion(ABC):
    """Lop co so truu tuong lam khuon mau cho moi sinh vat dong hanh."""
    
    def __init__(self, name: str, level: int = 1, **kwargs):
        self.name = name
        self.level = level
        # Chuyen cac tham so tu khoa con lai cho cac lop tiep theo trong chuoi MRO
        super().__init__(**kwargs)

    @abstractmethod
    def unleash_skill(self) -> None:
        """Phuong thuc truu tuong bat buoc moi sinh vat phai tu trien khai."""
        pass

    def __add__(self, other):
        """
        Nap chong toan tu + de xu ly tinh nang Lai tao sinh vat.
        Bay du lieu 2: Chan hanh vi lai tao khac loai hoac cong voi kieu du lieu la.
        """
        if type(self) != type(other):
            raise TypeError("Chi co the lai tao 2 sinh vat cung loai!")
        
        # Tap hop thong tin chung cho sinh vat moi
        new_name = f"{self.name} {other.name}"
        new_level = self.level + 1
        
        # Su dung ham type(self) de tu dong khoi tao dung class con hien tai tai runtime
        if isinstance(self, Dragon):
            return type(self)(
                name=new_name, 
                level=new_level,
                bonus_atk=self.bonus_atk + other.bonus_atk,
                bonus_speed=self.bonus_speed + other.bonus_speed
            )
        elif isinstance(self, Pet):
            return type(self)(
                name=new_name, 
                level=new_level,
                bonus_atk=self.bonus_atk + other.bonus_atk
            )
        elif isinstance(self, Mount):
            return type(self)(
                name=new_name, 
                level=new_level,
                bonus_speed=self.bonus_speed + other.bonus_speed
            )
        else:
            raise NotImplementedError("Loai sinh vat nay chua duoc ho tro lai tao.")


class Pet(Companion):
    """Lop bieu dien Thu cung ho tro tan cong."""
    
    def __init__(self, name: str, bonus_atk: int, level: int = 1, **kwargs):
        self.bonus_atk = bonus_atk
        # Truyen name, level va kwargs len de phan giai theo dung thu tu MRO
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self) -> None:
        print(f"[{self.name}] gam gu: Tan cong ke thu, gay {self.bonus_atk} sat thuong!")


class Mount(Companion):
    """Lop bieu dien Thu cuoi ho tro toc do di chuyen."""
    
    def __init__(self, name: str, bonus_speed: int, level: int = 1, **kwargs):
        self.bonus_speed = bonus_speed
        # Truyen name, level va kwargs len de phan giai theo dung thu tu MRO
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self) -> None:
        print(f"[{self.name}] hi vang: Tang toc do di chuyen them {self.bonus_speed} diem!")


class Dragon(Pet, Mount):
    """
    Lop bieu dien Rong Than - Thuc the da ke thua tu ca Pet va Mount.
    Bay du lieu 3: Xu ly tinh huong nut that initialization bang cach dieu phoi kwargs hop ly.
    """
    
    def __init__(self, name: str, bonus_atk: int, bonus_speed: int, level: int = 1):
        # Bung toa toan bo tham so vao kwargs de super() tu dong dieu phoi qua tung lop theo MRO
        super().__init__(
            name=name, 
            level=level, 
            bonus_atk=bonus_atk, 
            bonus_speed=bonus_speed
        )

    def unleash_skill(self) -> None:
        print(f"[{self.name}] thi uy:")
        # Chay lan luot cac ky nang cua cac lop cha trong chuoi ke thua de thien trien ca hai chieu thuc
        Pet.unleash_skill(self)
        Mount.unleash_skill(self)


# ==========================================
# 2. KỊCH BẢN CHẠY THỬ MÔ PHỎNG (TEST CASES)
# ==========================================

if __name__ == "__main__":
    print("=== BAT DAU KIEM TRA HE THONG BAN DONG HANH ===")

    # ------------------------------------------------------------------
    # TEST BAY 1: Kiem tra co che bao ve kien truc phan mem cua lop truu tuong
    # ------------------------------------------------------------------
    print("\n--- TEST BAY 1: Khoi tao truc tiep lop truu tuong Companion ---")
    try:
        loi_abc = Companion("Loi Sinh Vat")
    except TypeError as e:
        print(f"Thanh cong! He thong da ngan chan va nem ra loi: {e}")

    # ------------------------------------------------------------------
    # KỊCH BẢN KHOI TẠO CAC DOI TUONG HOP LE
    # ------------------------------------------------------------------
    print("\n--- Khoi tao cac sinh vat ban dau ---")
    p1 = Pet(name="Soi Trang", bonus_atk=50)
    p2 = Pet(name="Soi Den", bonus_atk=60)
    m1 = Mount(name="Hac Ma", bonus_speed=20)
    
    # Kiem tra xem linh hon thiet ke da ke thua cua Rong co giu nguyen ven chi so hay khong (Bay 3)
    d1 = Dragon(name="Rong Lua", bonus_atk=500, bonus_speed=200)

    print(f"Khoi tao hop le thanh cong:")
    print(f"  + Pet 1: {p1.name} (Atk: +{p1.bonus_atk})")
    print(f"  + Pet 2: {p2.name} (Atk: +{p2.bonus_atk})")
    print(f"  + Mount: {m1.name} (Speed: +{m1.bonus_speed})")
    print(f"  + Dragon: {d1.name} (Atk: +{d1.bonus_atk}, Speed: +{d1.bonus_speed})")

    # ------------------------------------------------------------------
    # KỊCH BẢN LAI TẠO HOP LỆ VÀ KIỂM TRA CHỈ SỐ CỘNG DỒN
    # ------------------------------------------------------------------
    print("\n--- Chuc nang 4: Lai tao hop le (Pet + Pet) ---")
    p3 = p1 + p2
    print(f">> Lai tao thanh cong! Nhan duoc sinh vat moi:")
    print(f"   Ten: {p3.name} | Cap: {p3.level} | Atk: +{p3.bonus_atk}")

    # ------------------------------------------------------------------
    # TEST BAY 2: Chan dung cac bien the lai tao di giao (Lai khac loai hoac sai kieu)
    # ------------------------------------------------------------------
    print("\n--- TEST BAY 2: Lai tao di giao (Khac loai va Sai kieu du lieu) ---")
    
    try:
        print("Thu nghiem 1: Lai tao giua Pet va Mount...")
        loi_lai_tap_1 = p1 + m1
    except TypeError as e:
        print(f"   Bat loi thanh cong: {e}")

    try:
        print("Thu nghiem 2: Lai tao giua Pet va mot con so nguyen...")
        loi_lai_tap_2 = p1 + 100
    except TypeError as e:
        print(f"   Bat loi thanh cong: {e}")

    # ------------------------------------------------------------------
    # KỊCH BẢN ĐA HÌNH: DUYỆT ĐỘI HÌNH VÀ TUNG CHIÊU THỨC ĐỒNG NHẤT
    # ------------------------------------------------------------------
    print("\n--- Chuc nang 1 & 5: Xuat chien tong luc (Tinh da hinh) ---")
    
    # Nap toan bo doi hinh da san sang vao danh sach xuat chien
    active_companions = [p3, m1, d1]
    
    print("--- TRANG THAI GIAO TRANH BAT DAU ---")
    # Vong lap da hinh: Goi duy nhat mot ten ham unleash_skill ma khong can bat ky cau lenh re nhanh nao
    for companion in active_companions:
        companion.unleash_skill()
        print("-" * 50)
        
    print("\n=== HE THONG HOAN THANH KIEM TRA TOAN DIEN VA AN TOAN ===")