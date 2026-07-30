class Kendaraan:
    def __init__(self, nomor_polisi, jenis):
        self.nomor_polisi = nomor_polisi
        self.jenis = jenis


class Stack:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)

    def is_empty(self):
        return len(self.data) == 0

    def pop(self):
        if not self.is_empty():
            return self.data.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.data[-1]
        return None

    def size(self):
        return len(self.data)


class Parkir:
    def __init__(self):
        self.stack = Stack()
        self.riwayat_data = []

    def kendaraan_masuk(self):
        nomor = input("Masukkan nomor polisi: ")
        jenis = input("Masukkan jenis kendaraan: ")

        kendaraan = Kendaraan(nomor, jenis)
        self.stack.push(kendaraan)

        self.riwayat_data.append(f"Masuk : {nomor}")

        print("Data kendaraan berhasil masuk.")

    def kendaraan_keluar(self):
        kendaraan = self.stack.pop()

        if kendaraan:
            self.riwayat_data.append(
                f"Keluar : {kendaraan.nomor_polisi}"
            )

            print("Kendaraan keluar:")
            print(
                f"{kendaraan.nomor_polisi} - {kendaraan.jenis}"
            )
        else:
            print("Parkiran kosong.")

    def kendaraan_depan(self):
        kendaraan = self.stack.peek()

        if kendaraan:
            print("Kendaraan terdepan:")
            print(
                f"{kendaraan.nomor_polisi} - {kendaraan.jenis}"
            )
        else:
            print("Parkiran kosong.")

    def tampil(self):
        if self.stack.is_empty():
            print("Tidak ada kendaraan di parkiran.")
        else:
            print("Daftar kendaraan:")
            nomor = 1

            for kendaraan in reversed(self.stack.data):
                print(
                    f"{nomor}. {kendaraan.nomor_polisi} - {kendaraan.jenis}"
                )
                nomor += 1

    def jumlah(self):
        print(f"Jumlah kendaraan: {self.stack.size()}")

    def tampil_riwayat(self):
        print("Riwayat aktivitas:")

        if len(self.riwayat_data) == 0:
            print("Belum ada aktivitas.")
        else:
            for i, data in enumerate(self.riwayat_data, 1):
                print(f"{i}. {data}")


p = Parkir()

while True:
    print("\n=== SISTEM PARKIR BERTINGKAT ===")
    print("1. Kendaraan masuk")
    print("2. Kendaraan keluar")
    print("3. Lihat kendaraan terdepan")
    print("4. Tampilkan semua kendaraan")
    print("5. Jumlah kendaraan")
    print("6. Riwayat kendaraan")
    print("7. Keluar")

    a = int(input("Pilih menu: "))

    if a == 1:
        p.kendaraan_masuk()

    elif a == 2:
        p.kendaraan_keluar()

    elif a == 3:
        p.kendaraan_depan()

    elif a == 4:
        p.tampil()

    elif a == 5:
        p.jumlah()

    elif a == 6:
        p.tampil_riwayat()

    elif a == 7:
        print("Keluar dari program.")
        break

    else:
        print("salah input.")