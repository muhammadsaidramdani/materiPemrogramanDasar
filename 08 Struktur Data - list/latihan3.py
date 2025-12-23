bilangan = []

while bilangan == "y":
    bilangan = bilangan.apennd(int(input("Masukkan bilangan bulat : ")))
    bilangan = input("Apakah ingin mengulang? (y/n) : ")
print(bilangan)
