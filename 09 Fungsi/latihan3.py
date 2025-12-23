def gd_pendonor(pendonor):
    return gd_pendonor

def gd_penerima(penerima):
    return gd_penerima


i_pendonor = input("Masukkan golongan darah Pendonor : ")
i_penerima = input("Masukkan golongan darah Penerima : ")
gd_pendonor = i_pendonor
gd_penerima = i_penerima


if gd_pendonor == "A" and gd_penerima == "A" or gd_pendonor == "A" and gd_penerima == "AB" :
    print("Penerimaan darah dapat dilakukan")
elif gd_pendonor == "B" and gd_penerima == "B" or gd_pendonor == "B" and gd_penerima == "AB" :
    print("Penerimaan darah dapat dilakukan")
elif gd_pendonor == "AB" and gd_penerima == "AB" :
    print("Penerimaan darah dapat dilakukan")
elif gd_pendonor == "O" and gd_penerima == "A" or gd_pendonor == "O" and gd_penerima == "B" or gd_pendonor == "O" and gd_penerima == "AB" or gd_pendonor == "O" and gd_penerima == "O" :
    print("Penerimaan darah dapat dilakukan")
else :
    print("Penerimaan darah tidak dapat dilakukan")


 