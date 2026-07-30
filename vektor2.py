nilai_mahasiswa = []

while True:

    print("\n====================================")
    print("ANALISIS NILAI MAHASISWA")
    print("====================================")
    print("1. Input Nilai")
    print("2. Tampilkan Nilai")
    print("3. Urutkan Nilai (Ascending)")
    print("4. Urutkan Nilai (Descending)")
    print("5. Nilai Tertinggi")
    print("6. Nilai Terendah")
    print("7. Rata-rata Nilai")
    print("8. Keluar")

    pilihan = input("Pilih menu: ")

    # Menu 1
    if pilihan == "1":

        nilai = int(input("Masukkan nilai: "))
        nilai_mahasiswa.append(nilai)

        print("Nilai berhasil ditambahkan.")

    # Menu 2
    elif pilihan == "2":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")
        else:

            print("\nDaftar Nilai:")

            for i in range(len(nilai_mahasiswa)):
                print(f"{i+1}. {nilai_mahasiswa[i]}")

    # Menu 3 Ascending
    elif pilihan == "3":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")

        else:

            for i in range(1, len(nilai_mahasiswa)):

                key = nilai_mahasiswa[i]
                j = i - 1

                while j >= 0 and nilai_mahasiswa[j] > key:
                    nilai_mahasiswa[j + 1] = nilai_mahasiswa[j]
                    j -= 1

                nilai_mahasiswa[j + 1] = key

            print("Nilai setelah diurutkan (Terkecil → Terbesar):")
            print(nilai_mahasiswa)

    # Menu 4 Descending
    elif pilihan == "4":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")

        else:

            for i in range(1, len(nilai_mahasiswa)):

                key = nilai_mahasiswa[i]
                j = i - 1

                while j >= 0 and nilai_mahasiswa[j] < key:
                    nilai_mahasiswa[j + 1] = nilai_mahasiswa[j]
                    j -= 1

                nilai_mahasiswa[j + 1] = key

            print("Nilai setelah diurutkan (Terbesar → Terendah):")
            print(nilai_mahasiswa)

    # Menu 5
    elif pilihan == "5":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")

        else:

            tertinggi = nilai_mahasiswa[0]

            for nilai in nilai_mahasiswa:

                if nilai > tertinggi:
                    tertinggi = nilai

            print("Nilai tertinggi:", tertinggi)

    # Menu 6
    elif pilihan == "6":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")

        else:

            terendah = nilai_mahasiswa[0]

            for nilai in nilai_mahasiswa:

                if nilai < terendah:
                    terendah = nilai

            print("Nilai terendah:", terendah)

    # Menu 7
    elif pilihan == "7":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")

        else:

            total = 0

            for nilai in nilai_mahasiswa:
                total += nilai

            rata_rata = total / len(nilai_mahasiswa)

            print("Rata-rata nilai:", round(rata_rata, 2))

    # Menu 8
    elif pilihan == "8":

        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")