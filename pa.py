class nilai:
    def __init__(self,desa):
        self.desa = desa
        self.next = None

class pointer:
    def __init__(self):
        self.awal = None
        self.lanjut = None
    def tambah(self):
        desa = input('masukan nama desa: ')
        
        baru = nilai(desa)
        
        if self.awal is None:
            self.awal = baru
            self.lanjut = self.awal
        else:
            bantu = self.awal
            while bantu.next:
                bantu =bantu.next
            bantu.next = baru
        print("Desa berhasil ditambahkan")
    def tampil(self):
        if self.awal is None:
            print("belum ada rute distribusi")
            return
        print(" ===Rute saat ini ===")
        bantu = self.awal
        while bantu:
            print('desa',bantu.desa)
            if bantu.next:
                print("|")
                print("v")
            else:
                print("|")
                print("v")
                print('selesai')
            bantu = bantu.next
        
        if self.lanjut:
            print('posisi saat ini : ',self.lanjut.desa)
    def salur(self):
        if self.awal is None:
            print("tidak ada data rute distribusi")
            return
        print("bantuan berhasil disalurkan ke desa ", self.awal.desa)
        print(self.awal.desa, "dihapus dari daftar distribusi")
        
        self.awal = self.awal.next
        self.lanjut = self.awal
        
        if self.awal is None :
            print("bantuan berhasil disalurkan semuanya")
    def hapus(self):
        if self.awal is None:
            print("belum ada data rute distribusi")
        
        desa = input("masukan nama desa yang dihapus: ")
        if self.awal.desa == desa :
            self.awal = self.awal.next
            self.lanjut = self.awal
            print(f"desa {desa} berhasil dibatalkan dari rute terdistribusi")
            
        load = self.awal
        now = self.awal.next
        
        while now:
            if now.desa == desa :
                load.next = now.next
                print(f"desa {desa} berhasil dibatalkan dari rute terdistribusi")
                return
            load = now
            now = now.next
            
            print("desa tidak ditemukan")

coba = pointer()    


while True:
    print("=== SISTEM TERDISTRIBUSI ===")
    print('1. Tambahkan desa tujuan')
    print('2. Salurkan Bantuan')
    print('3. Batalkan desa tujuan')
    print('4. Tampilkan Rute distribusi')
    print('5. Keluar')

    pilih = int(input('masukan piliha anda: '))

    if pilih == 1:
        coba.tambah()
    elif pilih == 2:
        coba.salur()
    elif pilih == 3:
        coba.hapus()
    elif pilih == 4:
        coba.tampil()
    elif pilih == 5:
        break
