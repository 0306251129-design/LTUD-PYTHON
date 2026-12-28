try:
    n = int(input("Hay nhap so nguyen duong: "))
    if n > 0:
        co_cap = False
        for a in range(1, n + 1):
            for b in range(a + 1, n + 1):
                if a + b == n:
                    print(a, b)
                    co_cap = True
        if not co_cap:
            print("Khong co")
    else:
        print("Loi! Vui long nhap so nguyen duong.")
except ValueError:
    print("Loi! Vui long nhap so nguyen duong.")
