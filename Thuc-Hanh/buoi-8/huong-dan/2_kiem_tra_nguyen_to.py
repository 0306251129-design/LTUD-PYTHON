import math
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True
try:
    n = int(input("Hay nhap so nguyen: "))
    print(la_so_nguyen_to(n))
except ValueError:
    print("Loi! Vui long nhap so nguyen hop le.")
