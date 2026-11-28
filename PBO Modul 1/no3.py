class Kendaraan:
    bahan_bakar = "Bensin"

    def __init__(self, merk, warna, tahun):
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info_kendaraan(self):
        print(f"Merk: {self.merk}")
        print(f"Warna: {self.warna}")
        print(f"Tahun: {self.tahun}")


# Membuat object
mobil = Kendaraan("Toyota", "Hitam", 2022)
motor = Kendaraan("Honda", "Merah", 2024)

# Mengakses instance attribute
mobil.info_kendaraan()
print()

motor.info_kendaraan()

# Mengakses class attribute
print("\nBahan bakar:", Kendaraan.bahan_bakar)