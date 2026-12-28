n = int(input())

nhiet_do = map(lambda c: c * 9 / 5 + 32, range(0, n * 5, 5))
for stt, f in enumerate(nhiet_do, start=1):
    print(stt, f"{f:.1f}")
