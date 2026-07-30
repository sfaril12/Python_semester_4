class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class object:
    def __init__(self):
        self.head = None
    def insert_first(self,data):
        new_node = node(data)
        new_node.next = self.head
        self.head = new_node
        print(f"{data} berhasil ditambahkan di awal")
    def insert_last(self,data):
        new_node = node(data)
        if self.head is None:
            self.head = new_node
            print(f"{data} berhasil ditambahkan")
            return
        current = self.head
        
        while current.next:
            current = current.next
        current.next = new_node

        print(f"{data} berhasil ditambahkan")
    def insert_after(self,target,data):
        current = self.head

        while current:
            if current.data == target:
                new_node = node(data)
                new_node.next = current.next
                current.next = new_node
                print(f"{data} berhasil ditambahkan")
                return
            current = current.next
        print("data target tidak ditemukan")
    def delete_first(self):
        if self.head is None:
            print('linked list kosong')
            return
        print(f'{self.head.data} berhasil dihapus')

        self.head = self.head.next
    def delete_last(self):
        if self.head is None:
            print('linked list kosong')
            return
        if self.head.next is None:
            print(f"{self.head.data} berhasil dihapus")
            self.head = None
            return
        current = self.head

        while current.next.next :
            current = current.next
        
        print(f"{current.next.data} berhasil dihapus")
        current.next = None
    def delete_value(self,value):
        if self.head is None:
            print('linked list kosong')
            return
        if self.head.data == value:
            self.head = self.head.next
            print(f"{value} berhasil dihapus")
        current = self.head

        while current.next:
            if current.next.data == value:
                current.next = current.next.next
                print(f"{value} berhasil dihapus")   
                return
            current = current.next

        print("data tidak ditemukan")

    def search(self, value):

        current = self.head
        posisi = 1

        while current:
            if current.data == value:
                print(f"data di temukan pada posisi ke -{posisi}")
                return
            posisi += 1
            current -current.next
        
        print('data tidak ditemukan')
    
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

ll = object()




while True:
    print("\n===== MENU LINKED LIST =====")
    print("1. tambah di awal")
    print("2. tambah di akhir")
    print("3. tambah setelah data")
    print("4. hapus data pertama")
    print("5. hapus data terakhir")
    print("6. hapus data tertentu")
    print("7. cari data")
    print("8. hitung jumlah node")
    print("9. tampilkan linkedd list")
    print("0. Keluar")

    pilihan = int(input("pilih menu: "))

    if pilihan == 1:
        data = input("Masukkan data : ")
        ll.insert_first(data)
    elif pilihan == 2:
        data = input("Masukkan data : ")
        ll.insert_last(data)
    elif pilihan == 3:
        target = input("Masukkan data target : ")
        data = input("Masukkan data baru : ")
        ll.insert_after(target, data)
    elif pilihan == 4:
        ll.delete_first()
    elif pilihan == 5:
        ll.delete_last()
    elif pilihan == 6:
        data = input("Masukkan data yang akan dihapus : ")
        ll.delete_value(data)
    elif pilihan == 7:
        data = input("Masukkan data yang dicari : ")
        ll.search(data)
    elif pilihan == 8:
        ll.count()
    elif pilihan == 9:
        ll.display()
    elif pilihan == 0:
        break
    else:
        print('maaf inputan anda tidak valid')