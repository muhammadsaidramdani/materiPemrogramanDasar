min_td = 100
max_td = 160
min_hb = 12.5
max_hb = 17

td = int(input("Masukkan tekanan darah anda: "))
hb = float(input("Masukkan kadar hb anda: "))

td_sesuai = td >= min_td and td<= max_td
hb_sesuai = td >= min_hb and hb <= max_hb

print(f"Boleh mendonor: {td_sesuai and hb_sesuai}")
