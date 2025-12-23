i = int(input("Masukkan sebuah bilangan :"))

if i % 3 == 0 and i % 5 == 0:
    print("Bilangan bulat dapat dibagi oleh 3 dan 5")
elif i % 3 == 0:
    print("Bilangan bulat dapat dibagi oleh 3")
elif i % 5 == 0:
    print("Bilangan bulat dapat dibagi oleh 5")
else:
    print(i)