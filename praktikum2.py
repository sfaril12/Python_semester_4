
class rental:
    def __init__(self,nomor_ps = None,nama_pelanggan=None,lama_main=None):
        self.nomor_ps = nomor_ps
        self.nama_pelanggan = nama_pelanggan
        self.lama_main = lama_main
    def tampil_data(self):
        total_main = 5000 * self.lama_main
        print(f" nomor PS : {self.nomor_ps} | nama pelanggan : {self.nama_pelanggan} | lama main : {self.lama_main} | total harga : {total_main}")
    
data_rental = []

while True:
    print("====== RENTAL PS =====")
    print("1. tambah rental")
    print("2. lihat data rental")
    print("3. update data rental")
    print("4. hapus data rental")
    print("5. keluar")
    
    pilihan=int(input("masukan pilihan anda : "))
    
    if pilihan == 1:
        print("===== TAMBAHKAN DATA RENTAL =====")
        a = int(input("nomor PS : "))
        b = input("nama pelanggan : ")
        c = int(input("lama main : "))
        
        data = rental(a,b,c)
        data_rental.append(data)
        print("\ndata berhasil ditambahkan")

    elif pilihan == 2:
        if len(data_rental) == 0:
            print("data rental tidak ditemukan")
        else:
            print("===== TAMPIL DATA =====")
            for i in (data_rental):
                i.tampil_data()

    elif pilihan == 3:
        print("===== UPDATE DATA =====")
        no = int(input("masukan nomor PS : "))
        
        for nomor in (data_rental):
            if nomor.nomor_ps == no:
                nomor.nama_pelanggan = input("update nama : ")
                nomor.lama_main = int(input("lama main : "))       
    elif pilihan == 4 :
        hapus = int(input("masukan nomor pelanggan yang ingin dihapus : "))
        
        for nomor in (data_rental):
            if nomor.nomor_ps == hapus:
                data_rental.remove(nomor)
                print("data rental berhasil dihapus")
    elif pilihan == 5 :
        break
    else: 
        print("pilihan tidak valid")    
          

    
    
    