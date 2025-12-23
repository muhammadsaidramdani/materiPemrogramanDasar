nama = input("Masukkan nama Anda : ")
umur = float(input("Masukkan umur Anda : "))

if umur < 1:
    print("Harga tiket Anda adalah gratis")
elif umur <= 5:
    print("Harga tiket Anda adalah Rp 15.000")
elif umur <= 10:
    print("Harga tiket Anda adalah Rp 20.000")
else:
    print("Harga tiket Anda adalah Rp 30.000 ")
