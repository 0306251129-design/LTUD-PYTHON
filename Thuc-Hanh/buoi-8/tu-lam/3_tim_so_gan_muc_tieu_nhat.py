try:
    m = int(input("Hay nhap so muc tieu: "))
    n = int(input("Hay nhap so luong phan tu: "))
    if n > 0:
        x = int(input("Hay nhap so nguyen thu 1: "))
        gan_nhat = x
        for i in range(n - 1):
            x = int(input("Hay nhap so nguyen tiep theo: "))
            if abs(x - m) < abs(gan_nhat - m):
                gan_nhat = x
        print("So gan nhat:", gan_nhat)
        print("Khoang cach:", abs(gan_nhat - m))
    else:
        print("Loi! Vui long nhap so luong phan tu lon hon 0.")
except ValueError:
    print("Loi! Vui long nhap so nguyen hop le.")
