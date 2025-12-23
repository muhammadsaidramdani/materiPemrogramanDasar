daftar_siswa = [
    {"nama" : "Upin", "bmi" : 19},
    {"nama" : "Ipin", "bmi" : 19.5},
    {"nama" : "Jarjit", "bmi" : 22},
    {"nama" : "Meimei", "bmi" : 20},
    {"nama" : "Ehsan", "bmi" : 26},
]
for s in daftar_siswa:
    nama = s["nama"]
    bmi = s["bmi"]

    if bmi >= 25:
        status_bmi = "Gemuk"
    elif bmi >= 18:
        status_bmi = "Normal"
    else:
        status_bmi = "Kurus"
    print(f"{nama} memiliki bmi {status_bmi}")