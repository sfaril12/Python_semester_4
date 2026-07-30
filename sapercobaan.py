# Program Manajemen Perpustakaan

total_denda = 0
jumlah_buku_terakhir = 0

while True:
    print("\n===== MANAJEMEN PERPUSTAKAAN =====")
    print("1. Pinjam Buku")
    print("2. Lama Pengunjung")
    print("3. Selesai")

    pilihan = input("Pilih menu : ")

    # ===========================
    # MENU PINJAM BUKU
    # ===========================
    # ===========================
# MENU PINJAM BUKU
# ===========================
    if pilihan == "1":

        nama = input("Nama Peminjam : ")
        jumlah_buku = int(input("Jumlah Buku yang Dipinjam : "))
        lama = int(input("Lama Peminjaman (hari) : "))

        jumlah_buku_terakhir = jumlah_buku

        print("\nMasukkan Judul Buku")

        # FOR
        for i in range(1, jumlah_buku + 1):
            judul = input("Judul Buku ke-" + str(i) + " : ")
            print("Buku", judul, "berhasil dipinjam.")

        # IF ELSE
        if lama > 7:
            terlambat = lama - 7
            denda = terlambat * 2000
            print("\nDenda : Rp", denda)
        else:
            denda = 0
            print("\nTidak ada denda.")

        total_denda += denda

    # ===========================
    # MENU LAMA PENGUNJUNG
    # ===========================
    elif pilihan == "2":

        nama = input("Nama Pengunjung : ")
        umur = int(input("Umur : "))

        print("\nMasukkan waktu dalam jam (24 jam)")
        masuk = int(input("Jam Masuk  : "))
        keluar = int(input("Jam Keluar : "))

        lama_kunjungan = keluar - masuk

        print("\n===== DATA PENGUNJUNG =====")
        print("Nama           :", nama)
        print("Umur           :", umur)
        print("Jam Masuk      :", masuk)
        print("Jam Keluar     :", keluar)
        print("Lama Berkunjung:", lama_kunjungan, "jam")

        # IF ELSE
        if lama_kunjungan >= 5:
            print("Status : Pengunjung Sangat Rajin")
        else:
            print("Status : Pengunjung Biasa")

    # ===========================
    # MENU SELESAI
    # ===========================
    elif pilihan == "3":
        print("terima kasih")
        break

    else:
        print("Menu tidak tersedia!")



