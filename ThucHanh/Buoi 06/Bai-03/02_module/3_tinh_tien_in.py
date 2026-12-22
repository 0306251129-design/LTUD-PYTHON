import tien_in

so_trang = int(input("Nhập số trang: "))
don_gia = int(input("Nhập đơn giá: "))

tien, tong = tien_in.tinh_thanh_toan(so_trang, don_gia)

print(tien)
print(tong)
