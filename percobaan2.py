class Reservasi:
    def __init__(self, id_reservasi, nama_tamu, nomor_kamar, jumlah_malam, harga_per_malam):
        self.id_reservasi = id_reservasi
        self.nama_tamu = nama_tamu
        self.nomor_kamar = nomor_kamar
        self.jumlah_malam = jumlah_malam
        self.harga_per_malam = harga_per_malam

    def total_bayar(self):
        return self.jumlah_malam * self.harga_per_malam


list_reservasi = []

while True:
    print("\n=== MENU RESERVASI HOTEL ===")
    print("1. Tambah Reservasi")
    print("2. Tampilkan Reservasi")
    print("3. Update Reservasi")
    print("4. Hapus Reservasi")
    print("5. Keluar")

    pilih = input("\nPilih menu : ")

    if pilih == "1":
        print("\n=== Tambah Reservasi ===")

        id_reservasi = input("ID Reservasi   : ")
        nama_tamu = input("Nama Tamu      : ")
        nomor_kamar = input("Nomor Kamar    : ")
        jumlah_malam = int(input("Jumlah Malam   : "))
        harga_per_malam = int(input("Harga/Malam    : "))

        reservasi = Reservasi(
            id_reservasi,
            nama_tamu,
            nomor_kamar,
            jumlah_malam,
            harga_per_malam
        )

        list_reservasi.append(reservasi)

        print("Reservasi berhasil ditambahkan!")

    elif pilih == "2":
        print("\n=== Data Reservasi ===")

        if len(list_reservasi) == 0:
            print("Data reservasi masih kosong")
        else:
            for data in list_reservasi:
                print("\n----------------------------")
                print("ID Reservasi  :", data.id_reservasi)
                print("Nama Tamu     :", data.nama_tamu)
                print("Nomor Kamar   :", data.nomor_kamar)
                print("Jumlah Malam  :", data.jumlah_malam)
                print("Harga/Malam   :", data.harga_per_malam)
                print("Total Bayar   :", data.total_bayar())

    elif pilih == "3":
        print("\n=== Update Reservasi ===")

        cari_id = input("Masukkan ID Reservasi : ")

        ditemukan = False

        for data in list_reservasi:
            if data.id_reservasi == cari_id:
                ditemukan = True

                print("Reservasi ditemukan!")

                data.nama_tamu = input("Nama Tamu Baru    : ")
                data.nomor_kamar = input("Nomor Kamar Baru  : ")
                data.jumlah_malam = int(input("Jumlah Malam Baru : "))
                data.harga_per_malam = int(input("Harga Baru        : "))

                print("Data reservasi berhasil diupdate!")
                break

        if ditemukan == False:
            print("Reservasi tidak ditemukan")

    elif pilih == "4":
        print("\n=== Hapus Reservasi ===")

        cari_id = input("Masukkan ID Reservasi : ")

        ditemukan = False

        for data in list_reservasi:
            if data.id_reservasi == cari_id:
                ditemukan = True

                list_reservasi.remove(data)

                print("Reservasi berhasil dihapus!")
                break

        if ditemukan == False:
            print("Reservasi tidak ditemukan")

    elif pilih == "5":
        print("Program selesai")
        break

    else:
        print("Menu tidak tersedia")