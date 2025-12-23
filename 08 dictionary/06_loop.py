mk = {
    "kode"  : "FTK6201",
    "nama"  : "Dasar Pemrograman",
    "sks"   : 3,
    "wajib" : True
}

# Loop untuk mendapatkan seluruh key pada dictionary
for m in mk:
    print(m)
    
# Loop untuk mendapatkan seluruh key dan value sekaligus
for k,v in mk.items():
    print(f"Key {k} pada dictionary bernilai: {v}")