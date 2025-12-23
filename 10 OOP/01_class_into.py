class Motor:
    def __init__(self, jenis, varian, warna):
        self.jenis = jenis
        self.varian = varian
        self.warna = warna

vario = Motor("vario", "125", "hitam")
pcx = Motor("PCX", "150", "putih")
beat = Motor("beat", "125", "hitam")

print(vario.warna)
print(pcx.varian)
print(beat.jenis)