class Kendaraan:
    def __init__(self, nomor_polisi, jenis):
        self.nomor_polisi = nomor_polisi
        self.jenis = jenis


class Stack:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)

    def pop(self):
        if not self.is_empty():
            return self.data.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.data[-1]
        return None

    def is_empty(self):
        return len(self.data) == 0

    def size(self):
        return len(self.data)


class ParkirBertingkat:
    def __init__(self):
        self.stack = Stack()
        self.riwayat = []

    def kendaraan_masuk(self):
        nomor = input("Nomor Polisi : ")
        jenis = input("Jenis Kendaraan : ")

        kendaraan = Kendaraan(nomor, jenis)
        self.stack.push(kendaraan)

        self.riwayat.append(f"Masuk {nomor}")

        print("Kendaraan berhasil masuk.")

    def kendaraan_keluar(self):
        kendaraan = self.stack.pop()

        if kendaraan:
            self.riwayat.append(f"Keluar {kendaraan.nomor_polisi}")

            print("Kendaraan Keluar :")
            print(f"{kendaraan.nomor_polisi} - {kendaraan.jenis}")
        else:
            print("Parkiran kosong.")

    def kendaraan_terdepan(self):
        kendaraan = self.stack.peek()

        if kendaraan:
            print("===== KENDARAAN TERDEPAN =====")
            print(f"{kendaraan.nomor_polisi} - {kendaraan.jenis}")
        else:
            print("Parkiran kosong.")

    def tampilkan_semua(self):
        if self.stack.is_empty():
            print("Tidak ada kendaraan.")
        else:
            print("===== DAFTAR KENDARAAN =====")

            nomor = 1
            for kendaraan in reversed(self.stack.data):
                print(
                    f"{nomor}. {kendaraan.nomor_polisi} - {kendaraan.jenis}"
                )
                nomor += 1

    def jumlah_kendaraan(self):
        print("Jumlah kendaraan :", self.stack.size())

    def riwayat_aktivitas(self):
        print("===== RIWAYAT AKTIVITAS =====")

        if len(self.riwayat) == 0:
            print("Belum ada aktivitas.")
        else:
            for i, data in enumerate(self.riwayat, 1):
                print(f"{i}. {data}")


parkir = ParkirBertingkat()

while True:
    print("\n===================================")
    print("      SISTEM PARKIR BERTINGKAT")
    print("===================================")
    print("1. Kendaraan Masuk")
    print("2. Kendaraan Keluar")
    print("3. Lihat Kendaraan Terdepan")
    print("4. Tampilkan Semua Kendaraan")
    print("5. Jumlah Kendaraan")
    print("6. Riwayat Aktivitas")
    print("7. Keluar")

    pilih = input("Pilih Menu : ")

    if pilih == "1":
        parkir.kendaraan_masuk()

    elif pilih == "2":
        parkir.kendaraan_keluar()

    elif pilih == "3":
        parkir.kendaraan_terdepan()

    elif pilih == "4":
        parkir.tampilkan_semua()

    elif pilih == "5":
        parkir.jumlah_kendaraan()

    elif pilih == "6":
        parkir.riwayat_aktivitas()

    elif pilih == "7":
        print("Program selesai.")
        break

    else:
        print("Menu tidak tersedia.")