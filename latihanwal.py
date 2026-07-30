class node :
    def __init__(self,lagu):
        self.lagu = lagu
        self.next = None
        self.prev = None

class lagu:
    def __init__(self):
        self.awal = None
        self.lanjut = None
    def tambah(self):
        lagu = input("masukan judul lagu: ")
        baru = node(lagu)
        if self.awal is None:
            self.awal = baru
            self.lanjut = baru
        else:
            bantu = self.awal
            
            while bantu.next:
                bantu = bantu.next
            
            bantu.next = baru
            bantu.prev = bantu
        print("lagu baru berhasil ditambahkan")
        
    def tampil(self):
        if self.awal is None:
            print("belum ada lagu yang ditambahkan")
            return
        print("daftar lagu: ")
        bantu = self.awal
        
        while bantu:
            if bantu == self.lanjut:
                print(" >> ",bantu.lagu )
            else:
                print(" ", bantu.lagu)
                
            bantu = bantu.next
            
coba = lagu()           
                        


while True:
    print("===Program mendengarkan lagu===")
    print("1. tambah lagu")
    print("2. putar lagu berikutnya")
    print("3. putar lagu sebelumnya")
    print("4. hapus lagu")
    print("5. tampil lagu")
    
    pilih = int(input("masukan pilihan anda: "))
    
    if pilih == 1 :
        coba.tambah()
    elif pilih == 2 :
        pass
    elif pilih == 3 :
        pass
    elif pilih == 4 :
        pass
    elif pilih == 5 :
        coba.tampil()
    elif pilih == 6 :
        break
    else:
        print("inputan anda tidak valid")
