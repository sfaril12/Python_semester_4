class Kendaraan:
    def __init__(self, plat, pemilik, jenis, jam):
        self.plat = plat
        self.pemilik = pemilik
        self.jenis = jenis
        self.jam = jam

    def tampilkan(self):
        print(f"Plat Nomor : {self.plat}")
        print(f"Pemilik    : {self.pemilik}")
        print(f"Jenis      : {self.jenis}")
        print(f"Jam Masuk  : {self.jam}")
        print("-" * 30)


class Parkiran:
    def __init__(self):
        self.data = []

    def tambah(self, kendaraan):
        self.data.append(kendaraan)
        print("Kendaraan berhasil masuk.")

    def tampilkan_semua(self):
        if len(self.data) == 0:
            print("Parkiran kosong.")
        else:
            for i, k in enumerate(self.data, start=1):
                print(f"\nData ke-{i}")
                k.tampilkan()

    def cari(self, plat):
        ditemukan = False

        for k in self.data:
            if k.plat == plat:
                print("\nData ditemukan")
                k.tampilkan()
                ditemukan = True
                break

        if not ditemukan:
            print("Data tidak ditemukan")

    def sortir_jam(self):

        n = len(self.data)

        for i in range(n):
            for j in range(n-i-1):

                if self.data[j].jam > self.data[j+1].jam:
                    self.data[j], self.data[j+1] = \
                    self.data[j+1], self.data[j]

        print("Data berhasil diurutkan")

    def kendaraan_keluar(self, plat):

        for i in range(len(self.data)):
            if self.data[i].plat == plat:

                keluar = self.data.pop(i)

                print(f"{keluar.plat} keluar parkiran")
                return

        print("Plat tidak ditemukan")

    def kendaraan_pertama(self):

        if len(self.data) == 0:
            print("Parkiran kosong")
        else:
            print("Kendaraan pertama masuk")
            self.data[0].tampilkan()

    def jumlah(self):
        print("Jumlah kendaraan:", len(self.data))


parkir = Parkiran()

while True:

    print("\n===== SISTEM PARKIR =====")
    print("1. Tambah Kendaraan")
    print("2. Tampilkan Data")
    print("3. Cari Kendaraan")
    print("4. Urutkan Jam Masuk")
    print("5. Kendaraan Keluar")
    print("6. Kendaraan Pertama")
    print("7. Jumlah Kendaraan")
    print("8. Keluar")

    pilih = input("Pilih menu : ")

    if pilih == "1":

        plat = input("Plat Nomor : ")
        pemilik = input("Pemilik    : ")
        jenis = input("Jenis      : ")
        jam = int(input("Jam Masuk  : "))

        obj = Kendaraan(
            plat,
            pemilik,
            jenis,
            jam
        )

        parkir.tambah(obj)

    elif pilih == "2":
        parkir.tampilkan_semua()

    elif pilih == "3":
        plat = input("Masukkan plat : ")
        parkir.cari(plat)

    elif pilih == "4":
        parkir.sortir_jam()

    elif pilih == "5":
        plat = input("Plat keluar : ")
        parkir.kendaraan_keluar(plat)

    elif pilih == "6":
        parkir.kendaraan_pertama()

    elif pilih == "7":
        parkir.jumlah()

    elif pilih == "8":
        print("Program selesai")
        break

    else:
        print("Pilihan salah")