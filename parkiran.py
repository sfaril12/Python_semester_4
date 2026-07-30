from datetime import datetime
import os
class kendaraan :
    def __init__(self,plat,jenis):
        self.plat = plat
        self.jenis = jenis
        self.waktu_masuk = datetime.now()
    def tampil_data(self):
        print("plat nomor : ",self.plat)
        print("Jenis      : ",self.jenis)
        print("Masuk jam  : ",self.waktu_masuk.strftime("%H:%M:%S"))
    def hitung_biaya(self):
        waktu_keluar = datetime.now()
        lama_parkir = (waktu_keluar - self.waktu_masuk).seconds // 3600
        
        if lama_parkir == 0:
            lama_parkir = 1
        if self.jenis.lower() == "motor":
            biaya = lama_parkir * 2000
        else:
            biaya = lama_parkir * 5000
        
        return biaya
    
class parkiran :
    def __init__(self):
        self.daftar_kendaraan = []
    def kendaraan_masuk(self):
        plat = input("Masukkan plat nomor : ")
        jenis = input("Masukkan jenis kendaraan (motor/mobil) : ")
        
        data_kendaraan = kendaraan(plat,jenis)
        self.daftar_kendaraan.append(data_kendaraan)
        
        print("kendaraan berhasil masuk parkiran! ")
    def tampil_kendaraan(self):
        if len(self.daftar_kendaraan) == 0:
            print("parkiran kosong")
        else:
            print("\n===== Daftar kendaraan =====")
            for kendaraan in self.daftar_kendaraan:
                kendaraan.tampil_data()
                print("---------------------------------------")
    def kendaraan_keluar(self):
        plat = input("Masukkan plat kendaraan keluar : ")
        
        for kendaraan in self.daftar_kendaraan:
            if kendaraan.plat == plat:
                biaya = kendaraan.hitung_biaya()
                print("Kendaraan ditemukan")
                print("Total biaya parkir : Rp ",biaya)
                
                self.daftar_kendaraan.remove(kendaraan)
                return
        print("kendaraan tidak ditemukan")

parkir = parkiran()

while True:
    print("\n ===== SISTEM MANAJEMEN PARKIR KAMPUS =====")
    print("1. Kendaraan masuk")
    print("2. Tampilkan kendaraan")
    print("3. Kendaraan keluar")
    print("4. Keluar")
    
    pilih = int(input("pilih menu : "))
    
    if pilih == 1:
        parkir.kendaraan_masuk()
        input()
        os.system('cls' if os.name == 'nt' else 'clear')
    elif pilih == 2:
        parkir.tampil_kendaraan()
        input()
        os.system('cls' if os.name == 'nt' else 'clear')
    elif pilih == 3:
        parkir.kendaraan_keluar()
        input()
        os.system('cls' if os.name == 'nt' else 'clear')
    elif pilih == 4:
        print("program selesai, sistem berhenti")
        break
    else:
        print("menu tidak tersedia")