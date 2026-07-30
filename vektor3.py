# Program Analisis Gaji Karyawan
# Menggunakan Array Based Sequence (List)

gaji_karyawan = []

# Fungsi Input Gaji
def input_gaji():
    jumlah = int(input("Masukkan jumlah karyawan: "))

    for i in range(jumlah):
        gaji = int(input(f"Masukkan gaji karyawan ke-{i+1}: "))
        gaji_karyawan.append(gaji)

    print("Data gaji berhasil ditambahkan!")

# Fungsi Tampilkan Gaji
def tampilkan_gaji():
    if len(gaji_karyawan) == 0:
        print("Data gaji masih kosong!")
    else:
        print("\nDaftar Gaji Karyawan:")
        for i, gaji in enumerate(gaji_karyawan, start=1):
            print(f"Karyawan {i}: Rp{gaji:,}")

# Insertion Sort Ascending
def urutkan_terendah():
    if len(gaji_karyawan) == 0:
        print("Data gaji masih kosong!")
        return

    data = gaji_karyawan.copy()

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = key

    print("\nGaji Terurut dari Terendah:")
    print(data)

# Insertion Sort Descending
def urutkan_tertinggi():
    if len(gaji_karyawan) == 0:
        print("Data gaji masih kosong!")
        return

    data = gaji_karyawan.copy()

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0 and data[j] < key:
            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = key

    print("\nGaji Terurut dari Tertinggi:")
    print(data)

# Gaji Tertinggi
def gaji_tertinggi():
    if len(gaji_karyawan) == 0:
        print("Data gaji masih kosong!")
    else:
        tertinggi = gaji_karyawan[0]

        for gaji in gaji_karyawan:
            if gaji > tertinggi:
                tertinggi = gaji

        print(f"Gaji Tertinggi: Rp{tertinggi:,}")

# Gaji Terendah
def gaji_terendah():
    if len(gaji_karyawan) == 0:
        print("Data gaji masih kosong!")
    else:
        terendah = gaji_karyawan[0]

        for gaji in gaji_karyawan:
            if gaji < terendah:
                terendah = gaji

        print(f"Gaji Terendah: Rp{terendah:,}")

# Rata-rata Gaji
def rata_rata_gaji():
    if len(gaji_karyawan) == 0:
        print("Data gaji masih kosong!")
    else:
        total = 0

        for gaji in gaji_karyawan:
            total += gaji

        rata = total / len(gaji_karyawan)

        print(f"Rata-rata Gaji: Rp{rata:,.2f}")

# Program Utama
while True:
    print("\n====================================")
    print("ANALISIS GAJI KARYAWAN")
    print("====================================")
    print("1. Input Gaji")
    print("2. Tampilkan Gaji")
    print("3. Urutkan Gaji Terendah")
    print("4. Urutkan Gaji Tertinggi")
    print("5. Gaji Tertinggi")
    print("6. Gaji Terendah")
    print("7. Rata-rata Gaji")
    print("8. Keluar")

    pilihan = input("Pilih menu (1-8): ")

    if pilihan == "1":
        input_gaji()

    elif pilihan == "2":
        tampilkan_gaji()

    elif pilihan == "3":
        urutkan_terendah()

    elif pilihan == "4":
        urutkan_tertinggi()

    elif pilihan == "5":
        gaji_tertinggi()

    elif pilihan == "6":
        gaji_terendah()

    elif pilihan == "7":
        rata_rata_gaji()

    elif pilihan == "8":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")