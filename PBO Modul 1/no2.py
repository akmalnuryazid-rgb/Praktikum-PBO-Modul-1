class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def ajar_mata_kuliah(self, mata_kuliah):
        return f"{self.nama} mengajar mata kuliah {mata_kuliah}"


# Membuat 2 object dosen
dosen1 = Dosen("Pak Budi", "001234")
dosen2 = Dosen("Bu Siti", "005678")

# Memanggil method
print(dosen1.ajar_mata_kuliah("Pemrograman Python"))
print(dosen2.ajar_mata_kuliah("Basis Data"))