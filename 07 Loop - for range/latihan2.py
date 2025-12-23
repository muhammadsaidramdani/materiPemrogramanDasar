n = int(input("Masukkan jumlah baris :"))
for i in range(1, n + 1):
    jarak = "  " * (n - i)
    baris = "* " * i
    print(jarak + baris)