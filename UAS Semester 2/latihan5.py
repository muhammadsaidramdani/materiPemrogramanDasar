nama_siswa = input("Masukkan nama siswa : ")
list_siswa = []

while nama_siswa != "S" or nama_siswa != "s":
    list_siswa.append(nama_siswa)
    nama_siswa = input("Masukkan nama siswa : ")
    print(list_siswa)
else:
    print("Sudah selesai")
    
