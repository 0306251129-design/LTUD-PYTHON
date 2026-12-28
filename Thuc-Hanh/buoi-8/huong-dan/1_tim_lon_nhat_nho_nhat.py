try:
    n = int(input("Hay nhap so luong phan tu: "))
    if n <= 0:
        raise ValueError
    x = int(input("Hay nhap so nguyen thu 1: "))
    lon_nhat = nho_nhat = x
    for i in range(n - 1):
        x = int(input("Hay nhap so nguyen tiep theo: "))
        if x > lon_nhat:
            lon_nhat = x
        if x < nho_nhat:
            nho_nhat = x
    print("So lon nhat:", lon_nhat)
    print("So nho nhat:", nho_nhat)
except ValueError:
    print("Loi! Vui long nhap so nguyen hop le.")
