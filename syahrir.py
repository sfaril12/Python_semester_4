from collections import deque

class DataPaket:
    def __init__(self, kode_resi, nama_pengirim, kota_tujuan, jenis):
        self.kode_resi = kode_resi
        self.nama_pengirim = nama_pengirim
        self.kota_tujuan = kota_tujuan
        self.jenis = jenis

    def tampil(self):
        return f"{self.kode_resi} | {self.nama_pengirim} | {self.kota_tujuan} | {self.jenis}"

class SistemJNT:
    def __init__(self):
        self.daftar_paket = deque()

    def tambah_reguler(self):
        kode = input("Nomor Resi : ")
        pengirim = input("Nama Pengirim : ")
        tujuan = input("Kota Tujuan : ")

        paket_baru = DataPaket(kode, pengirim, tujuan, "Reguler")
        self.daftar_paket.append(paket_baru)

        print("\nPaket reguler berhasil ditambahkan.")

    def tambah_express(self):
        kode = input("Nomor Resi : ")
        pengirim = input("Nama Pengirim : ")
        tujuan = input("Kota Tujuan : ")

        paket_baru = DataPaket(kode, pengirim, tujuan, "Express")
        self.daftar_paket.appendleft(paket_baru)

        print("\nPaket express mendapat prioritas.")

    def kirim_paket(self):
        if len(self.daftar_paket) == 0:
            print("\nTidak ada paket.")
        else:
            kirim = self.daftar_paket.popleft()
            print("\nPaket berhasil dikirim")
            print(kirim.tampil())

    def batalkan_terakhir(self):
        if len(self.daftar_paket) == 0:
            print("\nTidak ada paket.")
        else:
            batal = self.daftar_paket.pop()
            print("\nPaket dibatalkan")
            print(batal.tampil())

    def paket_pertama(self):
        if len(self.daftar_paket) == 0:
            print("\nAntrian kosong.")
        else:
            print("\nPaket pertama:")
            print(self.daftar_paket[0].tampil())

    def paket_terakhir(self):
        if len(self.daftar_paket) == 0:
            print("\nAntrian kosong.")
        else:
            print("\nPaket terakhir:")
            print(self.daftar_paket[-1].tampil())

    def tampil_semua(self):
        if len(self.daftar_paket) == 0:
            print("\nBelum ada paket.")
        else:
            print("\n===== DAFTAR ANTREAN PAKET =====")
            nomor = 1
            for data in self.daftar_paket:
                print(f"{nomor}. {data.tampil()}")
                nomor += 1


satu = SistemJNT()

while True:
    print("\n==============================")
    print("SISTEM PENGIRIMAN BARANG J&T")
    print("==============================")
    print("1. Tambah Paket Reguler")
    print("2. Tambah Paket Express")
    print("3. Kirim Paket")
    print("4. Batalkan Paket Terakhir")
    print("5. Lihat Paket Pertama")
    print("6. Lihat Paket Terakhir")
    print("7. Tampilkan Semua Paket")
    print("0. Keluar")

    pilihan_menu = input("Pilih Menu : ")

    if pilihan_menu == "1":
        satu.tambah_reguler()

    elif pilihan_menu == "2":
        satu.tambah_express()

    elif pilihan_menu == "3":
        satu.kirim_paket()

    elif pilihan_menu == "4":
        satu.batalkan_terakhir()

    elif pilihan_menu == "5":
        satu.paket_pertama()

    elif pilihan_menu == "6":
        satu.paket_terakhir()

    elif pilihan_menu == "7":
        satu.tampil_semua()

    elif pilihan_menu == "0":
        print("\nTerima kasih telah menggunakan Sistem J&T.")
        break

    else:
        print("\nMenu tidak tersedia.")