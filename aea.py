def input_express(self):
    nomor_resi2 = input("Nomor resi : ")
    identitas2 = input("Nama pengirim : ")
    lokasi2 = input("Kota tujuan : ")

    express = informasipaket(
        nomor_resi2,
        identitas2,
        lokasi2,
        "express"
    )

    self.data_pengiriman.appendleft(express)
    print("paket express berhasil ditambahkan")
    print()