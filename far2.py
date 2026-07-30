class ATM:
    def __init__(self):
        self.saldo = 1000000
        self.undo = []
        self.history = []

    def tarik(self, uang):
        if uang <= self.saldo:
            self.saldo -= uang
            self.undo.append(("tarik", uang))
            self.history.append(f"Tarik Rp{uang}")
            print("Berhasil tarik tunai.")
        else:
            print("Saldo tidak cukup!")

    def transfer(self, uang):
        if uang <= self.saldo:
            self.saldo -= uang
            self.undo.append(("transfer", uang))
            self.history.append(f"Transfer Rp{uang}")
            print("Transfer berhasil.")
        else:
            print("Saldo tidak cukup!")

    def batal(self):
        if self.undo:
            jenis, uang = self.undo.pop()

            self.saldo += uang

            print("Transaksi dibatalkan.")
            print(jenis, uang)
        else:
            print("Tidak ada transaksi.")

    def cek(self):
        print("Saldo :", self.saldo)

    def histori(self):
        for i, h in enumerate(self.history, 1):
            print(i, h)


atm = ATM()

while True:
    print("\n1. Tarik Tunai")
    print("2. Transfer")
    print("3. Batalkan")
    print("4. Cek Saldo")
    print("5. Histori")
    print("6. Keluar")

    p = int(input("Pilih : "))

    if p == 1:
        uang = int(input("Nominal : "))
        atm.tarik(uang)

    elif p == 2:
        uang = int(input("Nominal : "))
        atm.transfer(uang)

    elif p == 3:
        atm.batal()

    elif p == 4:
        atm.cek()

    elif p == 5:
        atm.histori()

    elif p == 6:
        break