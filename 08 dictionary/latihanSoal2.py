daftar_siswa = [
    {"nama" : "Upin", "nilai_uts" : 75},
    {"nama" : "Jarjit", "nilai_uts" : 64},
    {"nama" : "Meimei", "nilai_uts" : 80},
    {"nama" : "Susanti", "nilai_uts" : 82},
    {"nama" : "Ehsan", "nilai_uts" : 78},
    {"nama" : "Zoro", "nilai_uts" : 43},
]
nilai_terbesar = max(daftar_siswa)

for s in daftar_siswa:
    nama = s["nama"]
    nilai_uts = s["nilai_uts"]

    if nilai_uts > 80:
         print(f"{nama} memiliki nilai tertinggi yaitu {nilai_uts}")