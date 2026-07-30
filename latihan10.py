from collections import deque

class informasipaket:
    def __init__(self,kode_resi,identitas_pengirim,lokasi_tujuan,kategori_pengiriman):
        self.kode_resi = kode_resi
        self.identitas_pengirim = identitas_pengirim
        self.lokasi_tujuan = lokasi_tujuan
        self.kategori_pengiriman = kategori_pengiriman
    def __str__(self):
        return (f"{self.kode_resi} | {self.identitas_pengirim} | {self.lokasi_tujuan} | {self.kategori_pengiriman}" )

class sistem:
    def __init__(self):
        self.data_pengiriman = deque()
        self.riwayat_batal =[]
    def input_reguler(self):
        nomor_resi = input("Nomor resi : ")
        identitas = input("Nama pengirim : ")
        lokasi = input("kota tujuan : ")
        
        reguler = informasipaket(nomor_resi,identitas,lokasi,"reguler")
        self.data_pengiriman.append(reguler)
        print("paket reguler berhasil ditambahkan")
    def input_express(self):
        nomor_resi2 = input("Nomor resi : ")
        identitas2 = input("Nama pengirim : ")
        lokasi2 = input("kota tujuan : ")
        
        reguler2 = informasipaket(nomor_resi2,identitas2,lokasi2,"express")
        self.data_pengiriman.appendleft(reguler2)
        print("paket express berhasil ditambahkan")
        print()
    def kirim(self):
        if len(self.data_pengiriman) == 0:
            print("Tidak ada paket.\n")
            return
        paket_keluar = self.data_pengiriman.popleft()
        print("paket berhasil dikirim")
        print(paket_keluar)
        print()
    def batal(self):
        if len(self.data_pengiriman) == 0:
            print("Tidak ada paket.\n")
            return
        paket_batal = self.data_pengiriman.pop()
        print("paket dibatalkan adalah paket terakhir")
        print(paket_batal)
        print()
    def pertama(self):
        if len(self.data_pengiriman) == 0 :
            print("tidak ada paket")
            return
        else:
            print("paket pertama: ")
            print(self.data_pengiriman[0])
            print()
    def terakhir(self):
        if len(self.data_pengiriman) == 0 :
            print("tidak ada paket")
            return
        else:
            print("paket pertama: ")
            print(self.data_pengiriman[-1])
            print()
    def tampil(self):
        print ("daftar antrian:")
        print()
        if len(self.data_pengiriman) == 0 :
            print("tidak ada paket")
            return
        else:
            for urutan, data in enumerate(self.data_pengiriman, start=1):
                print(f"{urutan} | {data}")
        print()

        
        
a = sistem()
while True: 
    print("1. tambah paket reguler")
    print("2. tambah paket express")
    print("3. kirim paket")
    print("4. batalkan paket terakhir")
    print("5. lihat paket pertama")
    print("6. lihat paket terakhir")
    print("7. Tampilkan semua paket")
    print("8. keluar")

    pilih = int(input("masukan pilihan anda: "))

    if pilih == 1:
        a.input_reguler()
    elif pilih == 2:
        a.input_express()
    elif pilih == 3:
        a.kirim()
    elif pilih == 4:
        a.batal()
    elif pilih == 5:
        a.pertama()
    elif pilih == 6:
        a.terakhir()
    elif pilih == 7:
        a.tampil()
    elif pilih == 8:
        break
    else:
        print("pilihan anda tidak valid")