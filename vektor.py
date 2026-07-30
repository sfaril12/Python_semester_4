nilai_mahasiswa = []

while True:

    print("\n===== ANALISIS NILAI MAHASISWA =====")
    print("1. Input Nilai")
    print("2. Tampilkan Nilai")
    print("3. Urutkan Nilai (Terkecil → Terbesar)")
    print("4. Urutkan Nilai (Terbesar → Terkecil)")
    print("5. Nilai Tertinggi")
    print("6. Nilai Terendah")
    print("7. Rata-rata Nilai")
    print("8. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":

        nilai = int(input("Masukkan nilai: "))
        nilai_mahasiswa.append(nilai)

        print("Nilai berhasil ditambahkan.")

    elif pilihan == "2":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")
        else:
            print("\nDaftar Nilai:")
            for i in range(len(nilai_mahasiswa)):
                print(f"{i+1}. {nilai_mahasiswa[i]}")

    elif pilihan == "3":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")
        else:
            nilai_mahasiswa.sort()
            print("Nilai setelah diurutkan (Ascending):")
            print(nilai_mahasiswa)

    elif pilihan == "4":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")
        else:
            nilai_mahasiswa.sort(reverse=True)
            print("Nilai setelah diurutkan (Descending):")
            print(nilai_mahasiswa)

    elif pilihan == "5":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")
        else:
            print("Nilai tertinggi:", max(nilai_mahasiswa))

    elif pilihan == "6":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")
        else:
            print("Nilai terendah:", min(nilai_mahasiswa))

    elif pilihan == "7":

        if len(nilai_mahasiswa) == 0:
            print("Belum ada data nilai.")
        else:
            rata_rata = sum(nilai_mahasiswa) / len(nilai_mahasiswa)
            print("Rata-rata nilai:", round(rata_rata, 2))

    elif pilihan == "8":

        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")