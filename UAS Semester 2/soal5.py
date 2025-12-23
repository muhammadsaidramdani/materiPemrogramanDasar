daftar_siswa = ["Upin","Ipin","Jarjit","MeiMei","Ehsan"]
daftar_bmi = [19,19,5,22,20,26]
for i in range(len(daftar_siswa)):
    siswa = daftar_siswa[i]
    bmi = daftar_bmi[i]
    if bmi >= 25:
        status_bmi = "Gemuk"
    elif bmi >= 18:
        status_bmi = "Normal"
    else:
        status_bmi = "Kurus"
    print(f"{siswa} memiliki bmi {status_bmi}")