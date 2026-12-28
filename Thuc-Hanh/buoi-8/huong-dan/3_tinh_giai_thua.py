def giai_thua(n):
    tich = 1
    for i in range(1, n + 1):
        tich *= i
    return tich
try:
    n = int(input("Hay nhap so nguyen khong am: "))
    if n < 0:
        raise ValueError
    print("Giai thua la:", giai_thua(n))
except ValueError:
    print("Loi! Vui long nhap so nguyen khong am.")
