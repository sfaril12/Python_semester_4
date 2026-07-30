class barang:
    def __init__(self,nama,stok):
        self.nama = nama
        self.stok = stok
    def tampil(self):
        print("Nama barang : ",self.nama)
        print("Stok barang : ",self.stok)
        
class inven:
    
    def __init__(self):
        self.kese_barang = []
    def tambah_barang(self):
        name = input("masukan nama barang : ")
        stok = input("Berapa jumlah stok: ")
        
        barang_baru = barang(name,stok)
        self.kese_barang.append(barang_baru)
        print("barang berhasil ditambahkan")
    def tampilkan_barang(self):
        no = 1
        if len(self.kese_barang) == 0:
            print("data barang belum ada")
        else:
            print("No | Nama barang | Stok")
            for k in self.kese_barang :
                print(no," | ", k.nama, " | ", k.stok )
    def cari_barang(self):
        nama = input("input nama barang : ")
        
        for barang in self.kese_barang :
            if barang.nama.lower() == nama.lower():
                print("barang ditemukan")
                print("nama: ",barang.nama ," Jumlah stok : ", barang.stok )
                return
        print("barang tidak ditemukan")
    def ubah_barang(self):
        nama = input("masukan nama barang yang ingin diubah: ")
        ganti_stok = input("masukan stok barang yang baru : ")
        
         
        for barang in self.kese_barang :
            if barang.nama.lower() == nama.lower():
                print("barang ditemukan")
                barang.stok = ganti_stok
                print("stok sekarang : ",barang.stok)
    def hapus_barang(self):
        nama = input("masukan nama barang yang ingin di hapus : ")
        
        for barang in self.kese_barang :
            if barang.nama.lower() == nama.lower():
                self.kese_barang.remove(barang)
                print("barang dihapus")
                
        
        
        
pilih = inven()   
  
while True:
    print ("===== Sistem Investaris Toko =====")

    print("1. Tambah Barang")
    print("2. Tampilkan Barang")
    print("3. Cari Barang")
    print("4. Ubah Stok Barang")
    print("5. Hapus Barang")
    print("6. Keluar")

    print()
    pilihan = int(input("masukan pilihan: "))

    if pilihan == 1 :
        pilih.tambah_barang()
    elif pilihan == 2 :
        pilih.tampilkan_barang()
    elif pilihan == 3 :
        pilih.cari_barang()
    elif pilihan == 4 :
        pilih.ubah_barang()
    elif pilihan == 5 :
        pilih.hapus_barang()
    elif pilihan == 6 :
        break
    else:
        print("inputan tidak valid")
    