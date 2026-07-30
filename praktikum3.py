stack = []

while True:
    print("\n=== MENU STACK ===")
    print("1. Tambah Data (Push)")
    print("2. Hapus Data (Pop)")
    print("3. Tampilkan Stack")
    print("4. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        data = input("Masukkan nama: ")
        stack.append(data)
        print("Data berhasil ditambahkan")

    elif pilih == "2":
        if len(stack) > 0:
            print("Data keluar:", stack.pop())
        else:
            print("Stack kosong!")

    elif pilih == "3":
        print("\nIsi Stack:")
        for i in reversed(stack):
            print(i)

    elif pilih == "4":
        break

    else:
        print("Pilihan tidak valid")