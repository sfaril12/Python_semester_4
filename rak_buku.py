class Barang:
    def __init__(self, nama, stok):
        self.nama = nama
        self.stok = stok

    def tampilkan(self):
        print(f"Nama Barang : {self.nama}")
        print(f"Stok Barang : {self.stok}")


class Inventaris:
    def __init__(self):
        self.daftar_barang = []

    # Tambah Barang
    def tambah_barang(self, barang):
        self.daftar_barang.append(barang)
        print("Barang berhasil ditambahkan.")

    # Tampilkan Barang
    def tampilkan_barang(self):
        if len(self.daftar_barang) == 0:
            print("Belum ada barang.")
            return

        print("\nDaftar Barang")
        for i, barang in enumerate(self.daftar_barang, start=1):
            print(f"{i}. {barang.nama} | Stok: {barang.stok}")

    # Cari Barang
    def cari_barang(self, nama):
        for barang in self.daftar_barang:
            if barang.nama.lower() == nama.lower():
                print(f"Barang ditemukan: {barang.nama} | Stok: {barang.stok}")
                return

        print("Barang tidak ditemukan.")

    # Ubah Stok
    def ubah_stok(self, nama, stok_baru):
        for barang in self.daftar_barang:
            if barang.nama.lower() == nama.lower():
                barang.stok = stok_baru
                print("Stok berhasil diperbarui.")
                return

        print("Barang tidak ditemukan.")

    # Hapus Barang
    def hapus_barang(self, nama):
        for i in range(len(self.daftar_barang)):
            if self.daftar_barang[i].nama.lower() == nama.lower():
                self.daftar_barang.pop(i)
                print("Barang berhasil dihapus.")
                return

        print("Barang tidak ditemukan.")


# Program Utama
inventaris = Inventaris()

while True:
    print("\n===== SISTEM INVENTARIS TOKO =====")
    print("1. Tambah Barang")
    print("2. Tampilkan Barang")
    print("3. Cari Barang")
    print("4. Ubah Stok Barang")
    print("5. Hapus Barang")
    print("6. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        nama = input("Nama Barang: ")
        stok = int(input("Stok Barang: "))

        barang_baru = Barang(nama, stok)
        inventaris.tambah_barang(barang_baru)

    elif pilihan == "2":
        inventaris.tampilkan_barang()

    elif pilihan == "3":
        nama = input("Masukkan nama barang: ")
        inventaris.cari_barang(nama)

    elif pilihan == "4":
        nama = input("Nama barang yang ingin diubah stoknya: ")
        stok_baru = int(input("Masukkan stok baru: "))
        inventaris.ubah_stok(nama, stok_baru)

    elif pilihan == "5":
        nama = input("Nama barang yang ingin dihapus: ")
        inventaris.hapus_barang(nama)

    elif pilihan == "6":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")