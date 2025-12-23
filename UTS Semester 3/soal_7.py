def jumlah_real(n):
    if n == 1:
        return 1
    else:
        return n + jumlah_real(n-1) 