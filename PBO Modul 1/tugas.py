
class Mahasiswa:
    # Class attribute
    universitas = "STITEK Bontang"

    # Constructor
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    # Method untuk menampilkan identitas mahasiswa
    def perkenalan_diri(self):
        print("\n=== DATA MAHASISWA ===")
        print(f"Nama       : {self.nama}")
        print(f"NIM        : {self.nim}")
        print(f"Jurusan    : {self.jurusan}")
        print(f"IPK        : {self.ipk}")
        print(f"Universitas: {Mahasiswa.universitas}")

    # Method untuk memperbarui IPK
    def update_ipk(self, ipk_baru):
        if 0.0 <= ipk_baru <= 4.0:
            self.ipk = ipk_baru
            print(f"IPK {self.nama} berhasil diperbarui menjadi {self.ipk}")
        else:
            print("IPK harus berada antara 0.0 sampai 4.0")

    # Method untuk menentukan predikat kelulusan
    def predikat_kelulusan(self):
        if self.ipk >= 3.5:
            return "Cum Laude"
        elif self.ipk >= 3.0:
            return "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            return "Memuaskan"
        elif self.ipk >= 2.0:
            return "Lulus"
        else:
            return "Belum Memenuhi Syarat Kelulusan"


# Membuat 3 objek mahasiswa
mhs1 = Mahasiswa("Andi Saputra", "2026001", "Teknik Informatika", 3.85)
mhs2 = Mahasiswa("Siti Rahma", "2026002", "Teknik Informatika", 3.25)
mhs3 = Mahasiswa("Budi Santoso", "2026003", "Sistem Informasi", 2.75)


# Menampilkan data dan menjalankan semua method
print("===================================")
print(" PROGRAM DATA MAHASISWA STITEK")
print("===================================")

mhs1.perkenalan_diri()
print("Predikat Kelulusan:", mhs1.predikat_kelulusan())

mhs2.perkenalan_diri()
print("Predikat Kelulusan:", mhs2.predikat_kelulusan())

mhs3.perkenalan_diri()
print("Predikat Kelulusan:", mhs3.predikat_kelulusan())


# Demonstrasi update IPK
print("\n=== UPDATE IPK MAHASISWA ===")
mhs2.update_ipk(3.65)

print("\n=== DATA SETELAH UPDATE ===")
mhs2.perkenalan_diri()
print("Predikat Kelulusan:", mhs2.predikat_kelulusan())
