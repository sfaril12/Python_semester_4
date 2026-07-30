menu = 0

while menu != 3:
    print("\n===== MENU NESTED LOOP =====")
    print("1. Segitiga Tegak (While Loop)")
    print("2. Segitiga Terbalik (For Loop)")
    print("3. Keluar")

    menu = int(input("Pilih menu: "))

    if menu == 1:
        tinggi = int(input("Masukkan tinggi segitiga: "))

        i = 1
        while i <= tinggi:
            j = 1
            while j <= i:
                print("*", end=" ")
                j += 1
            print()
            i += 1

    elif menu == 2:
        tinggi = int(input("Masukkan tinggi segitiga: "))

        for i in range(tinggi, 0, -1):
            for j in range(i):
                print("*", end=" ")
            print()

    elif menu == 3:
        print("Terima kasih telah menggunakan program.")

    else:
        print("Menu tidak tersedia.")