class Tugas:
    def __init__(self, matkul):
        self.matkul = matkul


class TugasKuliah:
    def __init__(self):
        self.stack = []

    def tambah(self, matkul):
        self.stack.append(Tugas(matkul))

    def selesai(self):
        if self.stack:
            data = self.stack.pop()
            print("Tugas selesai:", data.matkul)

    def terakhir(self):
        if self.stack:
            print("Prioritas:", self.stack[-1].matkul)

    def tampil(self):
        for tugas in reversed(self.stack):
            print(tugas.matkul)


kuliah = TugasKuliah()

while True:
    print("\n1. Tambah Tugas")
    print("2. Selesaikan Tugas")
    print("3. Prioritas")
    print("4. Tampilkan")
    print("5. Keluar")

    p = int(input("Pilih: "))

    if p == 1:
        m = input("Mata kuliah: ")
        kuliah.tambah(m)

    elif p == 2:
        kuliah.selesai()

    elif p == 3:
        kuliah.terakhir()

    elif p == 4:
        kuliah.tampil()

    elif p == 5:
        break