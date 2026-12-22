da_hoc = int(input())
muc_tieu = int(input())
tinh_phan_tram = lambda h, m: min(h / m * 100, 100)
print(f"{tinh_phan_tram(da_hoc, muc_tieu):.2f}%")
