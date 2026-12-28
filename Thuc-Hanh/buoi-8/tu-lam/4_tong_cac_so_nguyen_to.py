def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
try:
    n = int(input("Hay nhap so nguyen duong: "))
    if n > 0:
        dem = 0
        tong = 0

        for i in range(2, n + 1):
            if la_so_nguyen_to(i):
                dem += 1
                tong += i
        print("So luong so nguyen to:", dem)
        print("Tong cac so nguyen to:", tong)
    else:
        print("Loi! Vui long nhap so nguyen duong.")
except ValueError:
    print("Loi! Vui long nhap so nguyen duong.")
