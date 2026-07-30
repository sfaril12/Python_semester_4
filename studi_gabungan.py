from collections import deque

pesanan = deque()

riwayat = []

pesanan.append("nasi goreng")
pesanan.append("mie ayam")
pesanan.append("bakso")

print("daftar pesanan :")
print(list(pesanan))

selesai = pesanan.popleft()
riwayat.append(selesai)

print("pesanan selesai : ",selesai)

print("pesanan menunggu :")
print(list(pesanan))

print("riwayat pesanan :")
print(list(riwayat))