from collections import deque


# ==========================
# CLASS DATA PAKET
# ==========================
class InformasiPaket:
    def __init__(self, kode_resi, identitas_pengirim,
                 lokasi_tujuan, kategori_pengiriman):

        self.kode_resi = kode_resi
        self.identitas_pengirim = identitas_pengirim
        self.lokasi_tujuan = lokasi_tujuan
        self.kategori_pengiriman = kategori_pengiriman

    def __str__(self):
        return (f"{self.kode_resi} | "
                f"{self.identitas_pengirim} | "
                f"{self.lokasi_tujuan} | "
                f"{self.kategori_pengiriman}")


# ==========================
# CLASS SISTEM J&T
# ==========================
class SistemJT:

    def __init__(self):
        self.daftar_pengiriman = deque()
        self.riwayat_batal = []

    # Paket reguler
    def input_reguler(self):

        nomor_resi = input("Nomor Resi : ")
        nama_pengirim = input("Nama Pengirim : ")
        kota_pengiriman = input("Kota Tujuan : ")

        objek_reguler = InformasiPaket(
            nomor_resi,
            nama_pengirim,
            kota_pengiriman,
            "Reguler"
        )

        self.daftar_pengiriman.append(objek_reguler)

        print("Paket reguler berhasil ditambahkan.\n")

    # Paket express
    def input_express(self):

        nomor_express = input("Nomor Resi : ")
        nama_express = input("Nama Pengirim : ")
        kota_express = input("Kota Tujuan : ")

        objek_express = InformasiPaket(
            nomor_express,
            nama_express,
            kota_express,
            "Express"
        )

        self.daftar_pengiriman.appendleft(objek_express)

        print("Paket express mendapat prioritas.\n")

    # Kirim paket
    def proses_pengiriman(self):

        if len(self.daftar_pengiriman) == 0:
            print("Tidak ada paket.\n")
            return

        paket_keluar = self.daftar_pengiriman.popleft()

        print("\nPaket berhasil dikirim")
        print(paket_keluar)
        print()

    # Batalkan paket terakhir
    def pembatalan_paket(self):

        if len(self.daftar_pengiriman) == 0:
            print("Tidak ada paket.\n")
            return

        paket_dibatalkan = self.daftar_pengiriman.pop()

        self.riwayat_batal.append(paket_dibatalkan)

        print("\nPaket dibatalkan")
        print(paket_dibatalkan)
        print()

    # Paket pertama
    def lihat_pertama(self):

        if len(self.daftar_pengiriman) == 0:
            print("Antrian kosong.\n")
        else:
            print("\nPaket pertama:")
            print(self.daftar_pengiriman[0])
            print()

    # Paket terakhir
    def lihat_terakhir(self):

        if len(self.daftar_pengiriman) == 0:
            print("Antrian kosong.\n")
        else:
            print("\nPaket terakhir:")
            print(self.daftar_pengiriman[-1])
            print()

    # Tampilkan semua
    def tampilkan_seluruh(self):

        print("\n===== DAFTAR ANTRIAN PAKET =====")

        if len(self.daftar_pengiriman) == 0:
            print("Kosong")
        else:
            for urutan_data, isi_data in enumerate(
                    self.daftar_pengiriman, start=1):
                print(f"{urutan_data}. {isi_data}")

        print()


# ==========================
# PROGRAM UTAMA
# ==========================
objek_jnt = SistemJT()

while True:

    print("======================================")
    print("   SISTEM PENGIRIMAN BARANG J&T")
    print("======================================")
    print("1. Tambah Paket Reguler")
    print("2. Tambah Paket Express")
    print("3. Kirim Paket")
    print("4. Batalkan Paket Terakhir")
    print("5. Lihat Paket Pertama")
    print("6. Lihat Paket Terakhir")
    print("7. Tampilkan Semua Paket")
    print("0. Keluar")

    pilihan_operator = input("Pilih Menu : ")

    if pilihan_operator == "1":
        objek_jnt.input_reguler()

    elif pilihan_operator == "2":
        objek_jnt.input_express()

    elif pilihan_operator == "3":
        objek_jnt.proses_pengiriman()

    elif pilihan_operator == "4":
        objek_jnt.pembatalan_paket()

    elif pilihan_operator == "5":
        objek_jnt.lihat_pertama()

    elif pilihan_operator == "6":
        objek_jnt.lihat_terakhir()

    elif pilihan_operator == "7":
        objek_jnt.tampilkan_seluruh()

    elif pilihan_operator == "0":
        print("Terima kasih telah menggunakan Sistem J&T.")
        break

    else:
        print("Menu tidak tersedia.\n")