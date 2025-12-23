
username = input('input username :')
password = input('input password :')
data = ['admin','12345','ramdan']
if(username == data[0]):
    if(password == data[1]):
        print('selamat datang di sistem penilaian')
        ipk = float(input('input ipk :'))
        if(ipk >= 3.50 and ipk <= 4.00):
           ket = 'Sempurna'
        elif(ipk >= 3.20 and ipk <= 3.49):
           ket = 'sangat memuaskan'
        elif(ipk >= 3.00 and ipk <= 3.19):
           ket ='memuaskan'
        elif(ipk >= 2.00 and ipk <= 2.99):
           ket ='cukup memuaskan'
        else:
           ket = 'kekurangan'
        print('nama : ',data[2])
        print('ipk :',ipk)
        print('keteranagan :',ket)
    else:
         print('password salah!')
else:
    print('username salah!')