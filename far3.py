class Dokumen:
    def __init__(self, nama, ukuran):
        self.nama = nama
        self.ukuran = ukuran


class ManajemenDokumen:
    def __init__(self):
        self.stack = []
        self.undo = []
        self.riwayat = []

    def tambah(self, nama, ukuran):
        dok = Dokumen(nama, ukuran)
        self.stack.append(dok)
        self.riwayat.append("Tambah " + nama)
        print("Dokumen berhasil ditambahkan.")

    def hapus(self):
        if self.stack:
            data = self.stack.pop()
            self.undo.append(data)
            self.riwayat.append("Hapus " + data.nama)
            print("Dokumen dihapus :", data.nama)

    def undo_hapus(self):
        if self.undo:
            data = self.undo.pop()
            self.stack.append(data)
            self.riwayat.append("Undo " + data.nama)
            print("Dokumen dipulihkan.")

    def lihat_terakhir(self):
        if self.stack:
            data = self.stack[-1]
            print(data.nama, "-", data.ukuran, "MB")

    def tampil(self):
        for i, d in enumerate(reversed(self.stack), 1):
            print(i, d.nama, f"({d.ukuran} MB)")

    def aktivitas(self):
        for i, a in enumerate(self.riwayat, 1):
            print(i, a)


dok = ManajemenDokumen()

while True:
    print("\n1. Tambah")
    print("2. Hapus")
    print("3. Undo")
    print("4. Lihat Terakhir")
    print("5. Tampilkan")
    print("6. Riwayat")
    print("7. Keluar")

    p = int(input("Pilih : "))

    if p == 1:
        nama = input("Nama : ")
        ukuran = int(input("Ukuran : "))
        dok.tambah(nama, ukuran)

    elif p == 2:
        dok.hapus()

    elif p == 3:
        dok.undo_hapus()

    elif p == 4:
        dok.lihat_terakhir()

    elif p == 5:
        dok.tampil()

    elif p == 6:
        dok.aktivitas()

    elif p == 7:
        break