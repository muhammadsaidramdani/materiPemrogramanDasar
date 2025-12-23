def hitung_na(tugas, uts, uas):
     na = 0.3 * tugas + 0.3 * uts + 0.4* uas
     return na

def hitung_grade(tugas, uts, uas):
     na = hitung_na(tugas, uts, uas)
     grade = "E"
     if na >= 85:
          grade = "A"
     elif na >= 70:
          grade = "B"
     elif na >= 55:
          grade = "C"
     elif na >= 40:
          grade = "D"
     return grade

grd = hitung_grade(85, 80, 95)
print(grd)