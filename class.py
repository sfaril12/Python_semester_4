class pemain:
    def __init__(self,orang,skor):
        self.orang = orang
        self.skor = skor
    def tampil(self):
        print(self.orang, " - ",self.skor)
class asek:
    def __init__(self):
        self.jumlah_pemain = []
    def tambah_pemain(self):
        nama = input("masukan nama pemain : ")
        skor = int(input("masukan skor pemain : "))
        data = pemain(nama,skor)
        self.jumlah_pemain.append(data)
        print("data berhasil ditambahkan")
    def tampilkan_data(self):
      
        if len(self.jumlah_pemain) == 0:
            print("belum ada data yang dimasukan")
        else:
            no = 1
            print(" === daftar pemain ===")
            for k in self.jumlah_pemain :
                print(no,". ",k.orang," - ", k.skor)
                no += 1
    def cari_pemain(self):
        if len(self.jumlah_pemain) == 0:
            print("belum ada data yang dimasukan")
        else:
            nama = input("masukan nama pemain yang dicari : ")
            print("=== pemain yang dicari ===")
            for k in self.jumlah_pemain :
                if k.orang.lower() == nama.lower() :
                    print (f" {k.orang} - {k.skor}")
                    return
            print("nama yang dicari tidak ada")
    def hapus_pemain(self):
        if len(self.jumlah_pemain) == 0:
            print("belum ada data yang dimasukan")
        else:
            nama = input("masukan nama pemain yang ingin dihapus : ")
            for k in self.jumlah_pemain :
                if k.orang.lower() == nama.lower() :
                    self.jumlah_pemain.remove(k)
                    print(f"{nama} berhasil di hapus")
                    return
            print("nama yang dicari tidak ada")
    def top(self):
        if len(self.jumlah_pemain) == 0:
            print("Belum ada data pemain")
            return
        ranking = self.jumlah_pemain[:]

    
        for i in range(1, len(ranking)):
            key = ranking[i]
            j = i - 1

            while j >= 0 and ranking[j].skor < key.skor:
                ranking[j + 1] = ranking[j]
                j -= 1

            ranking[j + 1] = key

        print("\n=== TOP 3 PEMAIN ===")

        batas = min(3, len(ranking))

        for i in range(batas):
            print(f"{i+1}. {ranking[i].orang} - {ranking[i].skor}")
        
           

lol = asek()    
        
while True:
    print("=" * 20)
    print("    Sistem ranking game")
    print("=" * 20)
    
    print("1. tambah skor pemain")
    print("2. lihat skor pemain")
    print("3. cari pemain")
    print("4. Hapus pemain")
    print("5 Top 3 pemain")
    print("6. keluar")
    
    pilihan = int(input("masukan pilihan anda: "))
    if pilihan == 1:
        lol.tambah_pemain()
    elif pilihan == 2:
        lol.tampilkan_data()
    elif pilihan == 3:
        lol.cari_pemain()
    elif pilihan == 4:
        lol.hapus_pemain()
    elif pilihan == 5:
        lol.top()
    elif pilihan == 6:
        break
    else:
        print("inputan tidak valid")
        
    
    