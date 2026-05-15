# Parent Class
class Employee:
    def __init__(self, nama, id_karyawan, gaji_pokok):
        self.nama = nama
        self.id_karyawan = id_karyawan
        self.gaji_pokok = gaji_pokok

    def tampilkan_info(self):
        print(f"Nama: {self.nama}")
        print(f"ID Karyawan: {self.id_karyawan}")
        print(f"Gaji Pokok: Rp{self.gaji_pokok}")


# Child Class Manager
class Manager(Employee):
    def __init__(self, nama, id_karyawan, gaji_pokok, departemen, bonus):
        super().__init__(nama, id_karyawan, gaji_pokok)
        self.departemen = departemen
        self.bonus = bonus

    def hitung_gaji(self):
        return self.gaji_pokok + self.bonus

    def tampilkan_info(self):
        super().tampilkan_info()
        print(f"Departemen: {self.departemen}")
        print(f"Bonus: Rp{self.bonus}")
        print(f"Total Gaji: Rp{self.hitung_gaji()}")


# Child Class Staff
class Staff(Employee):
    def __init__(self, nama, id_karyawan, gaji_pokok, posisi, lembur):
        super().__init__(nama, id_karyawan, gaji_pokok)
        self.posisi = posisi
        self.lembur = lembur

    def hitung_gaji(self):
        return self.gaji_pokok + self.lembur

    def tampilkan_info(self):
        super().tampilkan_info()
        print(f"Posisi: {self.posisi}")
        print(f"Uang Lembur: Rp{self.lembur}")
        print(f"Total Gaji: Rp{self.hitung_gaji()}")


# Implementasi Subtyping
daftar_karyawan = [
    Manager("Andi", "M001", 8000000, "IT", 2000000),
    Staff("Budi", "S001", 5000000, "Programmer", 1000000)
]

for karyawan in daftar_karyawan:
    print("\n=== DATA KARYAWAN ===")
    karyawan.tampilkan_info()
