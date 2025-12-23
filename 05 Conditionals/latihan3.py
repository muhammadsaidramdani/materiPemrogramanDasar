nilai_tugas = int(input("Masukkan nilai Tugas Anda : "))
nilai_uts = int(input("Masukkan nilai UTS Anda : "))
nilai_uas = int(input("Masukkan nilai UAS Anda : "))

nilai_akhir = (nilai_tugas * 0.3) + (nilai_uts * 0.3) + (nilai_uas * 0.4)

if nilai_akhir >= 85 :
    print("Nilai Grade Anda : A")
elif nilai_akhir >= 70 :
    print("Nilai Grade Anda : B")
elif nilai_akhir >= 55 :
    print("Nilai Grade Anda : C")
elif nilai_akhir >= 40 :
    print("Nilai Grade Anda : D")
else :
    print("Nilai Grade Anda : E")