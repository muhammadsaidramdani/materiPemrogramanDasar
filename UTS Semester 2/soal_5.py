tb = int(input("Tinggi badan (cm): "))
bb = int(input("Berat badan (kg): "))

tb_meter = tb / 100
bmi = bb / tb_meter ** 2
kelebihan_bb = bb > 25

print(f"BMI: {bmi:.2f}, kelebihan berat badan: {kelebihan_bb}")