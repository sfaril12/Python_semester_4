class Barang:
    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga


class Keranjang:
    def __init__(self):
        self.stack = []

    def tambah(self, nama, harga):
        self.stack.append(Barang(nama, harga))
        print("Barang ditambahkan.")

    def hapus(self):
        if self.stack:
            data = self.stack.pop()
            print("Barang dihapus:", data.nama)

    def terakhir(self):
        if self.stack:
            print("Barang terakhir:", self.stack[-1].nama)

    def total(self):
        jumlah = sum(b.harga for b in self.stack)
        print("Total belanja:", jumlah)

    def tampil(self):
        for b in reversed(self.stack):
            print(b.nama, "-", b.harga)


cart = Keranjang()

while True:
    print("\n1. Tambah Barang")
    print("2. Hapus Barang")
    print("3. Barang Terakhir")
    print("4. Total Belanja")
    print("5. Tampilkan")
    print("6. Keluar")

    p = int(input("Pilih: "))

    if p == 1:
        nama = input("Nama barang: ")
        harga = int(input("Harga: "))
        cart.tambah(nama, harga)

    elif p == 2:
        cart.hapus()

    elif p == 3:
        cart.terakhir()

    elif p == 4:
        cart.total()

    elif p == 5:
        cart.tampil()

    elif p == 6:
        break