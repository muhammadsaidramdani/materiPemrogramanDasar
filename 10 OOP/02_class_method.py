class Motor:
    def __init__(self, jenis, varian, warna):
        self.jenis = jenis
        self.varian = varian
        self.warna = warna

    def tampilkan_info(self):
        print(f"Motor jenis {self.jenis}, varian {self.varian}, warna {self.warna}")

vario = Motor("vario", "125", "hitam")
pcx = Motor("PCX", "150", "putih")
beat = Motor("beat", "125", "hitam")

vario.tampilkan_info()
pcx.tampilkan_info()
beat.tampilkan_info()