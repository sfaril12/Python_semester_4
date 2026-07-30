lanjut = "y"

while lanjut == "y":

    print("\n=================================")
    print("     SISTEM PEMESANAN LAUNDRY")
    print("=================================")
    print("1. Cuci Kering")
    print("2. Cuci Setrika")
    print("3. Express")
    print("catatan : diskon 15% jika lebih dari 100.000 Rb")
    print()

    nama = input("Nama Pelanggan : ")
    paket = input("Pilih Paket (1/2/3) : ")
    berat = float(input("Berat Cucian (Kg) : "))

    if paket == "1":
        nama_paket = "Cuci Kering"
        harga = 7000

    elif paket == "2":
        nama_paket = "Cuci Setrika"
        harga = 10000

    elif paket == "3":
        nama_paket = "Express"
        harga = 15000

    else:
        print("Pilihan paket tidak tersedia.")
        continue

    total = harga * berat

    if total > 100000:
        diskon = total * 0.15
    else:
        diskon = 0

    bayar = total - diskon

    print("\n========== STRUK ==========")
    print("Nama Pelanggan :", nama)
    print("Paket Laundry  :", nama_paket)
    print("Berat Cucian   :", berat, "Kg")
    print("Total Harga    : Rp", total)
    print("Diskon         : Rp", diskon)
    print("Total Bayar    : Rp", bayar)

    print()

    for i in range(3):
        print("Terima kasih telah menggunakan jasa laundry kami.")

    lanjut = input("\nLayani pelanggan berikutnya? (y/t) : ")

print("\nProgram selesai.")