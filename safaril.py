# ==============================
# PROGRAM SINGLE LINKED LIST
# ==============================

# Membuat Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Membuat Linked List
class LinkedList:
    def __init__(self):
        self.head = None

    # Menambah data di awal
    def insert_first(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        print(f"{data} berhasil ditambahkan di awal.")

    # Menambah data di akhir
    def insert_last(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            print(f"{data} berhasil ditambahkan.")
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node
        print(f"{data} berhasil ditambahkan di akhir.")

    # Menambah data setelah node tertentu
    def insert_after(self, target, data):
        current = self.head

        while current:
            if current.data == target:
                new_node = Node(data)
                new_node.next = current.next
                current.next = new_node
                print(f"{data} berhasil ditambahkan setelah {target}.")
                return

            current = current.next

        print("Data target tidak ditemukan.")

    # Menghapus data pertama
    def delete_first(self):
        if self.head is None:
            print("Linked List kosong.")
            return

        print(f"{self.head.data} berhasil dihapus.")
        self.head = self.head.next

    # Menghapus data terakhir
    def delete_last(self):
        if self.head is None:
            print("Linked List kosong.")
            return

        if self.head.next is None:
            print(f"{self.head.data} berhasil dihapus.")
            self.head = None
            return

        current = self.head

        while current.next.next:
            current = current.next

        print(f"{current.next.data} berhasil dihapus.")
        current.next = None

    # Menghapus data tertentu
    def delete_value(self, value):
        if self.head is None:
            print("Linked List kosong.")
            return

        if self.head.data == value:
            self.head = self.head.next
            print(f"{value} berhasil dihapus.")
            return

        current = self.head

        while current.next:
            if current.next.data == value:
                current.next = current.next.next
                print(f"{value} berhasil dihapus.")
                return

            current = current.next

        print("Data tidak ditemukan.")

    # Mencari data
    def search(self, value):
        current = self.head
        posisi = 1

        while current:
            if current.data == value:
                print(f"Data ditemukan pada posisi ke-{posisi}")
                return

            posisi += 1
            current = current.next

        print("Data tidak ditemukan.")

    # Menghitung jumlah node
    def count(self):
        current = self.head
        jumlah = 0

        while current:
            jumlah += 1
            current = current.next

        print("Jumlah node =", jumlah)

    # Menampilkan Linked List
    def display(self):
        if self.head is None:
            print("Linked List kosong.")
            return

        current = self.head

        print("\nIsi Linked List :")

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


# ==========================
# PROGRAM UTAMA
# ==========================

ll = LinkedList()

while True:
    print("\n========== MENU LINKED LIST ==========")
    print("1. Tambah di Awal")
    print("2. Tambah di Akhir")
    print("3. Tambah Setelah Data")
    print("4. Hapus Data Pertama")
    print("5. Hapus Data Terakhir")
    print("6. Hapus Data Tertentu")
    print("7. Cari Data")
    print("8. Hitung Jumlah Node")
    print("9. Tampilkan Linked List")
    print("0. Keluar")

    pilihan = input("Pilih menu : ")

    if pilihan == "1":
        data = input("Masukkan data : ")
        ll.insert_first(data)

    elif pilihan == "2":
        data = input("Masukkan data : ")
        ll.insert_last(data)

    elif pilihan == "3":
        target = input("Masukkan data target : ")
        data = input("Masukkan data baru : ")
        ll.insert_after(target, data)

    elif pilihan == "4":
        ll.delete_first()

    elif pilihan == "5":
        ll.delete_last()

    elif pilihan == "6":
        data = input("Masukkan data yang akan dihapus : ")
        ll.delete_value(data)

    elif pilihan == "7":
        data = input("Masukkan data yang dicari : ")
        ll.search(data)

    elif pilihan == "8":
        ll.count()

    elif pilihan == "9":
        ll.display()

    elif pilihan == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak tersedia.")