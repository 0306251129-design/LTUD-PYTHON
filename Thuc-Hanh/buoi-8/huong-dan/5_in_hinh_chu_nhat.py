try:
    hang = int(input("Hay nhap so hang: "))
    cot = int(input("Hay nhap so cot: "))
    if hang <= 0 or cot <= 0:
        raise ValueError
    for i in range(hang):
        for j in range(cot):
            print("*", end="")
        print()
except ValueError:
    print("Loi! Vui long nhap so nguyen duong.")
