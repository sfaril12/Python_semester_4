class Film:
    def __init__(self, kode, judul, genre, durasi, harga_tiket, jumlah_penonton):
        self.kode = kode
        self.judul = judul
        self.genre = genre
        self.durasi = durasi
        self.harga_tiket = harga_tiket
        self.jumlah_penonton = jumlah_penonton

    def status_film(self):
        if self.jumlah_penonton > 100:
            return "Film Populer"
        else:
            return "Film Biasa"

    def pendapatan(self):
        return self.harga_tiket * self.jumlah_penonton

list_film = []

while True:
    print("\n===== MENU BIOSKOP =====")
    print("1. Tambah Film")
    print("2. Tampilkan Film")
    print("3. Update Film")
    print("4. Hapus Film")
    print("5. Hitung Pendapatan")
    print("6. Keluar")

    pilihan = input("Pilih menu : ")


    if pilihan == "1":
        print("\n=== Tambah Film ===")

        kode = input("Masukkan Kode Film : ")
        judul = input("Masukkan Judul Film : ")
        genre = input("Masukkan Genre Film : ")
        durasi = int(input("Masukkan Durasi Film : "))
        harga_tiket = int(input("Masukkan Harga Tiket : "))
        jumlah_penonton = int(input("Masukkan Jumlah Penonton : "))

        film = Film(kode, judul, genre, durasi, harga_tiket, jumlah_penonton)

        list_film.append(film)

        print("Film berhasil ditambahkan!")

    elif pilihan == "2":
        print("\n=== Data Film ===")

        if len(list_film) == 0:
            print("Data film masih kosong")
        else:
            for film in list_film:
                print("---------------------------")
                print("Kode Film       :", film.kode)
                print("Judul           :", film.judul)
                print("Genre           :", film.genre)
                print("Durasi          :", film.durasi, "menit")
                print("Harga Tiket     : Rp", film.harga_tiket)
                print("Jumlah Penonton :", film.jumlah_penonton)
                print("Status          :", film.status_film())

    elif pilihan == "3":
        print("\n=== Update Film ===")

        kode = input("Masukkan Kode Film : ")

        ditemukan = False

        for film in list_film:
            if film.kode == kode:
                ditemukan = True

                print("Film ditemukan!")

                film.judul = input("Judul Baru : ")
                film.genre = input("Genre Baru : ")
                film.durasi = int(input("Durasi Baru : "))
                film.harga_tiket = int(input("Harga Tiket Baru : "))
                film.jumlah_penonton = int(input("Jumlah Penonton Baru : "))

                print("Data film berhasil diupdate!")

        if ditemukan == False:
            print("Film tidak ditemukan")

    elif pilihan == "4":
        print("\n=== Hapus Film ===")

        kode = input("Masukkan Kode Film : ")

        ditemukan = False

        for film in list_film:
            if film.kode == kode:
                ditemukan = True
                list_film.remove(film)
                print("Film berhasil dihapus")
                break

        if ditemukan == False:
            print("Film tidak ditemukan")


    elif pilihan == "5":
        print("\n=== Hitung Pendapatan Film ===")

        kode = input("Masukkan Kode Film : ")

        ditemukan = False

        for film in list_film:
            if film.kode == kode:
                ditemukan = True

                print("\n=== Detail Pendapatan ===")
                print("Judul Film      :", film.judul)
                print("Harga Tiket     : Rp", film.harga_tiket)
                print("Jumlah Penonton :", film.jumlah_penonton)
                print("Status Film     :", film.status_film())
                print("Pendapatan      : Rp", film.pendapatan())

        if ditemukan == False:
            print("Film tidak ditemukan")

 
    elif pilihan == "6":
        print("Program selesai")
        break

    else:
        print("Menu tidak tersedia")
