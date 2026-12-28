def thong_ke_chu_so(n):
    dem = 0
    tong = 0
    if n == 0:
        return 1, 0
    while n > 0:
        chu_so = n % 10
        if chu_so % 2 == 0:
            dem = dem + 1
        tong = tong + chu_so
        n = n // 10
    return dem, tong
try:
    n = int(input("Hay nhap so nguyen khong am: "))
    if n >= 0:
        dem, tong = thong_ke_chu_so(n)
        print("So chu so chan:", dem)
        print("Tong cac chu so:", tong)
    else:
        print("Loi! Vui long nhap so nguyen khong am.")
except ValueError:
    print("Loi! Vui long nhap so nguyen khong am.")
