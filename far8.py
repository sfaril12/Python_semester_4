class Edit:
    def __init__(self, efek):
        self.efek = efek


class Editor:
    def __init__(self):
        self.stack = []

    def tambah(self, efek):
        self.stack.append(Edit(efek))
        print("Efek ditambahkan.")

    def undo(self):
        if self.stack:
            data = self.stack.pop()
            print("Undo:", data.efek)

    def terakhir(self):
        if self.stack:
            print("Efek terakhir:", self.stack[-1].efek)

    def tampil(self):
        for e in reversed(self.stack):
            print(e.efek)


edit = Editor()

while True:
    print("\n1. Tambah Efek")
    print("2. Undo")
    print("3. Efek Terakhir")
    print("4. Riwayat")
    print("5. Keluar")

    p = int(input("Pilih: "))

    if p == 1:
        efek = input("Nama efek: ")
        edit.tambah(efek)

    elif p == 2:
        edit.undo()

    elif p == 3:
        edit.terakhir()

    elif p == 4:
        edit.tampil()

    elif p == 5:
        break