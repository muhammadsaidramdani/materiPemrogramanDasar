n = int(input("Masukkan angka :"))
n = n + 1
for i in range(1, n, 2):
    jarak = " " * (n-i-1)
    bintang = "* " * i
    print(jarak + bintang)