class Aktivitas:
    def __init__(self, nama, kuota):
        self.nama = nama
        self.kuota = kuota


class KuotaInternet:
    def __init__(self):
        self.kuota = 10000
        self.undo = []
        self.history = []

    def topup(self, jumlah):
        self.kuota += jumlah
        self.history.append(f"Isi Kuota +{jumlah} MB")
        print("Top up berhasil.")

    def streaming(self, jumlah):
        if jumlah <= self.kuota:
            self.kuota -= jumlah
            self.undo.append(Aktivitas("Streaming", jumlah))
            self.history.append(f"Streaming -{jumlah} MB")
            print("Streaming berhasil.")
        else:
            print("Kuota tidak cukup.")

    def download(self, jumlah):
        if jumlah <= self.kuota:
            self.kuota -= jumlah
            self.undo.append(Aktivitas("Download", jumlah))
            self.history.append(f"Download -{jumlah} MB")
            print("Download berhasil.")
        else:
            print("Kuota tidak cukup.")

    def batal(self):
        if self.undo:
            data = self.undo.pop()
            self.kuota += data.kuota
            print("Aktivitas dibatalkan :", data.nama)
        else:
            print("Tidak ada aktivitas.")

    def cek(self):
        print("Sisa kuota :", self.kuota, "MB")

    def histori(self):
        for i, h in enumerate(self.history, 1):
            print(i, h)


internet = KuotaInternet()

while True:
    print("\n1. Isi Kuota")
    print("2. Streaming")
    print("3. Download")
    print("4. Undo")
    print("5. Cek Kuota")
    print("6. Histori")
    print("7. Keluar")

    p = int(input("Pilih : "))

    if p == 1:
        j = int(input("Kuota : "))
        internet.topup(j)

    elif p == 2:
        j = int(input("Kuota streaming : "))
        internet.streaming(j)

    elif p == 3:
        j = int(input("Kuota download : "))
        internet.download(j)

    elif p == 4:
        internet.batal()

    elif p == 5:
        internet.cek()

    elif p == 6:
        internet.histori()

    elif p == 7:
        break