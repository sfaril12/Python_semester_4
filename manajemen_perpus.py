class PelangganLaundry:
    def __init__(self, id_pelanggan, nama, berat, layanan):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.berat = berat
        self.layanan = layanan

    def tampilkan(self):
        print(f"ID       : {self.id_pelanggan}")
        print(f"Nama     : {self.nama}")
        print(f"Berat    : {self.berat} Kg")
        print(f"Layanan  : {self.layanan}")
        print("-" * 30)


class AntrianLaundry:
    def __init__(self):
        self.antrian = []

    def tambah_pelanggan(self, pelanggan):
        self.antrian.append(pelanggan)
        print("Pelanggan berhasil ditambahkan!")

    def tampilkan_antrian(self):
        if len(self.antrian) == 0:
            print("Antrian kosong!")
        else:
            print("\n=== DAFTAR ANTRIAN ===")
            for i, pelanggan in enumerate(self.antrian, start=1):
                print(f"\nAntrian ke-{i}")
                pelanggan.tampilkan()

    def hapus_pelanggan(self):
        if len(self.antrian) == 0:
            print("Antrian kosong!")
        else:
            selesai = self.antrian.pop(0)
            print(f"{selesai.nama} telah selesai dilayani.")

    def cari_pelanggan(self, id_cari):
        ditemukan = False

        for pelanggan in self.antrian:
            if pelanggan.id_pelanggan == id_cari:
                print("\nData ditemukan:")
                pelanggan.tampilkan()
                ditemukan = True
                break

        if not ditemukan:
            print("Data tidak ditemukan.")

    def jumlah_antrian(self):
        print("Jumlah pelanggan:", len(self.antrian))


# Program Utama
laundry = AntrianLaundry()

while True:
    print("\n===== MENU LAUNDRY =====")
    print("1. Tambah Pelanggan")
    print("2. Tampilkan Antrian")
    print("3. Selesaikan Laundry")
    print("4. Cari Pelanggan")
    print("5. Jumlah Antrian")
    print("6. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        id_pelanggan = input("ID Pelanggan : ")
        nama = input("Nama          : ")
        berat = float(input("Berat (Kg)    : "))
        layanan = input("Layanan       : ")

        pelanggan = PelangganLaundry(
            id_pelanggan,
            nama,
            berat,
            layanan
        )

        laundry.tambah_pelanggan(pelanggan)

    elif pilihan == "2":
        laundry.tampilkan_antrian()

    elif pilihan == "3":
        laundry.hapus_pelanggan()

    elif pilihan == "4":
        id_cari = input("Masukkan ID yang dicari: ")
        laundry.cari_pelanggan(id_cari)

    elif pilihan == "5":
        laundry.jumlah_antrian()

    elif pilihan == "6":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")