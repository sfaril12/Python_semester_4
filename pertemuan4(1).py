queue = []

while True:
    print("\n=== MENU QUEUE ===")
    print("1. Tambah Data (Enqueue)")
    print("2. Hapus Data (Dequeue)")
    print("3. Tampilkan Queue")
    print("4. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        data = input("Masukkan nama: ")
        queue.append(data)
        print("Data berhasil ditambahkan")

    elif pilih == "2":
        if len(queue) > 0:
            print("Data keluar:", queue.pop(0))
        else:
            print("Queue kosong!")

    elif pilih == "3":
        print("\nIsi Queue:")
        for i in queue:
            print(i)

    elif pilih == "4":
        break

    else:
        print("Pilihan tidak valid")