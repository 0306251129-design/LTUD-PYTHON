try:
    n = int(input("Hay nhap so nguyen duong: "))
    if n > 0:
        for i in range(n, 0, -1):
            print(i)
    else:
        print("Loi! Vui long nhap so nguyen duong.")
except ValueError:
    print("Loi! Vui long nhap so nguyen.")
