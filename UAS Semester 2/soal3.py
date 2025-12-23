input_ipk = float(input("Masukkan nilai IPK Kamu : "))
semester = int(input("Masukkan semester anda : "))
if input_ipk >= 3.5 and semester < 8:
    print("Anda boleh mengambil SKS Kuliah lebih")
else:
    print("Anda tidak boleh mengambil SKS Kuliah lebih")
