class Pesanan:
    def __init__(self, nama, menu):
        self.nama = nama
        self.menu = menu


class Restoran:
    def __init__(self):
        self.stack = []
        self.undo = []

    def tambah(self, nama, menu):
        self.stack.append(Pesanan(nama, menu))
        print("Pesanan berhasil ditambahkan.")

    def selesai(self):
        if self.stack:
            data = self.stack.pop()
            self.undo.append(data)
            print("Pesanan selesai:", data.menu)

    def batal(self):
        if self.undo:
            data = self.undo.pop()
            self.stack.append(data)
            print("Pesanan dikembalikan.")

    def terakhir(self):
        if self.stack:
            data = self.stack[-1]
            print(data.nama, "-", data.menu)

    def tampil(self):
        for i, p in enumerate(reversed(self.stack), 1):
            print(i, p.nama, "-", p.menu)


resto = Restoran()

while True:
    print("\n1. Tambah Pesanan")
    print("2. Pesanan Selesai")
    print("3. Undo")
    print("4. Pesanan Terakhir")
    print("5. Tampilkan")
    print("6. Keluar")

    p = int(input("Pilih: "))

    if p == 1:
        nama = input("Nama: ")
        menu = input("Menu: ")
        resto.tambah(nama, menu)

    elif p == 2:
        resto.selesai()

    elif p == 3:
        resto.batal()

    elif p == 4:
        resto.terakhir()

    elif p == 5:
        resto.tampil()

    elif p == 6:
        break