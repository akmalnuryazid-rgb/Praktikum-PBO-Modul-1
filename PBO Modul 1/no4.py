class ManajerInventori:
    def __init__(self):
        self.inventori = {}

    def tambah_barang(self, nama, jumlah):
        if nama in self.inventori:
            self.inventori[nama] += jumlah
        else:
            self.inventori[nama] = jumlah

        return f"Berhasil menambahkan {jumlah} {nama}"

    def hapus_barang(self, nama, jumlah):
        if nama in self.inventori:
            if jumlah <= self.inventori[nama]:
                self.inventori[nama] -= jumlah

                if self.inventori[nama] == 0:
                    del self.inventori[nama]

                return f"Stok {nama} berhasil dikurangi"

            return "Stok barang tidak mencukupi"

        return "Barang tidak ditemukan"

    def lihat_inventori(self):
        print("\nDaftar Inventori:")
        if not self.inventori:
            print("Inventori kosong")
        else:
            for nama, jumlah in self.inventori.items():
                print(f"{nama}: {jumlah} unit")


# Membuat object
toko = ManajerInventori()

# Menambahkan barang
print(toko.tambah_barang("Laptop", 10))
print(toko.tambah_barang("Mouse", 15))

# Melihat inventori
toko.lihat_inventori()

# Mengurangi stok
print("\n" + toko.hapus_barang("Laptop", 3))

# Melihat inventori kembali
toko.lihat_inventori()