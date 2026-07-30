stok = 100
menu = 0

while menu != 4:
    print("\n=== MENU STOK BARANG ===")
    print("1. Lihat Stok")
    print("2. Tambah Stok")
    print("3. Kurangi Stok")
    print("4. Keluar")

    menu = int(input("Pilih menu: "))

    if menu == 1:
        print("Stok saat ini:", stok)

    elif menu == 2:
        tambah = int(input("Jumlah barang yang ditambahkan: "))
        stok += tambah

    elif menu == 3:
        kurang = int(input("Jumlah barang yang diambil: "))

        if kurang <= stok:
            stok -= kurang
        else:
            print("Stok tidak mencukupi.")

    elif menu == 4:
        print("Terima kasih.")

    else:
        print("Menu tidak tersedia.")