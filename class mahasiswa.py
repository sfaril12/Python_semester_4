import os

class mahasiswa:
    def __init__(self,nama=None,nim=None,nilaiuts=None,nilaiuas=None,tugas=None):
        self._nama=nama
        self._nim=nim
        self.__nilaiuts=nilaiuts
        self.__nilaiuas=nilaiuas
        self.__nilaitugas=tugas
    def tampil_data(self):
        if self._nama ==None :
            print("data belum di input")
        else:
            ratarata= float((self.__nilaiuts+self.__nilaiuas+self.__nilaitugas)/3)
            print("\n===== TAMPILKAN DATA MAHASISWA =====")
            print("nama      : ",self._nama)
            print("nim       : ",self._nim)
            print("rata-rata : ",ratarata)
            if (ratarata > 80):
                print("index     : A")
            elif (ratarata > 70 and ratarata <= 80):
                print("index     : B")
            elif (ratarata >60  and ratarata <= 70):
                print("index     : C")
            elif (ratarata > 50 and ratarata <= 60):
                print("index     : D")
            elif (ratarata <= 50):
                print("index     : E")
            else:
                print("index     : error,nilai invalid")
    def ganti(self,nama,nim,nilaiuts,nilaiuas,tugas):
        self._nama=nama
        self._nim=nim
        self.__nilaiuts=nilaiuts
        self.__nilaiuas=nilaiuas
        self.__nilaitugas=tugas

person = mahasiswa()

while True:
    print("===== PROGRAM INPUT DATA MAHASISWA =====")
    print("1. Input data")
    print("2. Lihat data")
    print("3. keluar")
    
    pilihan =int(input("masukan pilihan anda: "))
    
    if pilihan == 1:
        print("\n===== INPUT DATA")
        a = input("Masukan nama        : ")
        b = input("Masukan nim         : ")
        c = int(input("Masukan nilai UTS   : "))
        d = int(input("Masukan nilai UAS   : "))
        e = int(input("Masukan nilai tugas : "))
        person.ganti(a,b,c,d,e)
        input()
        os.system('cls' if os.name == 'nt' else 'clear')
    elif pilihan == 2:
        person.tampil_data()
        input()
        os.system('cls' if os.name == 'nt' else 'clear')
    elif pilihan == 3:
        print("terima kasih telah menggunakan layanan")
        break
    else: 
        print("pilihan invalid")
        input()
        os.system('cls' if os.name == 'nt' else 'clear')