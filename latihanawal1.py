class Node:
    def __init__(self, url):
        self.url = url
        self.prev = None
        self.next = None


class BrowserHistory:
    def __init__(self, homepage):
        self.current = Node(homepage)

    def visit(self, url):
        baru = Node(url)

        # Hapus riwayat forward jika ada
        self.current.next = None

        # Hubungkan node baru
        baru.prev = self.current
        self.current.next = baru

        # Pindahkan current
        self.current = baru

        print(f"\n[Sistem] Mengunjungi: {url}")

    def back(self):
        if self.current.prev is not None:
            self.current = self.current.prev
            print(f"\n[Sistem] Back sukses. Sekarang di: {self.current.url}")
        else:
            print("\n[Sistem] Tidak bisa kembali. Sudah di halaman pertama.")

    def forward(self):
        if self.current.next is not None:
            self.current = self.current.next
            print(f"\n[Sistem] Forward sukses. Sekarang di: {self.current.url}")
        else:
            print("\n[Sistem] Tidak ada halaman berikutnya.")

    # TEMPLATE (JANGAN DIUBAH)
    def display_history(self):
        head = self.current

        while head.prev is not None:
            head = head.prev

        history_list = []

        temp = head

        while temp is not None:
            if temp == self.current:
                history_list.append(f"[{temp.url}*]")
            else:
                history_list.append(temp.url)

            temp = temp.next

        print("\n--- Alur Riwayat Saat Ini ---")
        print(" <-> ".join(history_list))
        print("-----------------------------")


# ================= PROGRAM =================

print("=== SIMULASI NAVIGASI RIWAYAT BROWSER ===")

homepage = input("Masukkan halaman utama (homepage): ")

browser = BrowserHistory(homepage)

print(f"\n[Sistem] Membuka halaman utama: {homepage}")

while True:

    print("\nPilih Menu:")
    print("1. Kunjungi Halaman Baru (visit)")
    print("2. Kembali (back)")
    print("3. Maju (forward)")
    print("4. Lihat Seluruh Riwayat")
    print("5. Keluar")

    pilihan = input("Masukkan pilihan (1-5): ")

    if pilihan == "1":
        url = input("Masukkan URL/Nama halaman baru: ")
        browser.visit(url)
        browser.display_history()

    elif pilihan == "2":
        browser.back()
        browser.display_history()

    elif pilihan == "3":
        browser.forward()
        browser.display_history()

    elif pilihan == "4":
        browser.display_history()

    elif pilihan == "5":
        print("\nTerima kasih telah menggunakan Browser History.")
        break

    else:
        print("\nPilihan tidak valid!")