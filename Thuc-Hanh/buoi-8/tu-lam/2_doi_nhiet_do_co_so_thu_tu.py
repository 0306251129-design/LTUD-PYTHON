try:
    n = int(input("Hay nhap so luong nhiet do: "))
    if n > 0:
        nhiet_do = map(lambda c: c * 9 / 5 + 32, range(0, n * 5, 5))
        for stt, f in enumerate(nhiet_do, start=1):
            print(stt, f"{f:.1f}")
    else:
        print("Loi! Vui long nhap so nguyen duong.")
except ValueError:
    print("Loi! Vui long nhap so nguyen duong.")
