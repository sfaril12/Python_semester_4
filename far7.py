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
        self.current.next = None
        
        baru.prev = self.current
        self.current.next = baru
        
        self.current = baru
        
        print(f"sistem mengunjungi : {url}")
    def back(self):
       if self.current.prev is not None:
           self.current = self.current.prev
           print(f"sistem back sukses. sekarangn di : {self.current.url}")
       else:
           print("sistem tidak bisa kembali")
    def forward(self):
        if self.current.next is not None:
           self.current = self.current.next
           print(f"sistem forward sukses. sekarangn di : {self.current.url}")
        else:
           print("sistem tidak ada halaman berikutnya")
    def display_history(self):
        head = self.current
        while head.prev is not None:
            head = head.prev
        history_list = []
        temp = head
        while temp is not None:
            if temp == self.current:
                history_list.append(f"[{temp.url}]")
            else:
                history_list.append(temp.url)
            temp = temp.next
        print(" <-> ".join(history_list))
        print()
        
print("=== simulasi navigasi riwayat browser ===")

nilai = input("masukan halaman utama : ")

coba = BrowserHistory(nilai)

print(f"sistem membuka halaman utama : {nilai}")

while True:
    
    print("1.Kunjungi halaman baru(visit)")
    print("2.kembali (back)")
    print("3.maju (forward)")
    print("4.lihat seluruh riwayat")
    print("5.keluar")
    
    pilih = int(input("masukan pilihan (1-5): "))
    
    if pilih == 1:
        url = input("masukan URl halaman baru : ")
        coba.visit(url)
        coba.display_history()
        pass
    elif pilih == 2:
        coba.back()
        coba.display_history()
        pass
    elif pilih == 3:
        coba.forward()
        coba.display_history()
    elif pilih == 4:
        coba.display_history()
    elif pilih == 5:
        break
    else:
        print("pilihan yang anda masukan tidak valid")