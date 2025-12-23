class Siswa:
    def __init__(self, nama, bb, tb):
        self.nama = nama
        self.berat_badan = bb
        self.tinggi_badan = tb

    def bmi (self):
        return self.berat_badan / ((self.tinggi_badan / 100) ** 2)

    def kategori_bmi(self):
        bmi = self.bmi()
        if bmi >= 25:
            return "Gemuk"
        elif bmi >=17:
            return "Normal"
        else:
            return "Kurus"

    
     