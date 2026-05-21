so_hd = int(input("Nhập số lượng hóa đơn trong ca : "))

lon_nhat = 0
nho_nhat = 0

for i in range(so_hd):
    gia_tri = float(input(f"Nhập giá trị hóa đơn thứ {i + 1} : "))

    if i == 0:
        lon_nhat = gia_tri
        nho_nhat = gia_tri
    else:
        if gia_tri > lon_nhat:
            lon_nhat = gia_tri

        if gia_tri < nho_nhat:
            nho_nhat = gia_tri

print("--- KẾT QUẢ KIỂM TOÁN CA ---")

if lon_nhat == nho_nhat:
    print(f"Hóa đơn lớn nhất và nhỏ nhất bằng nhau : {lon_nhat} VND")
else:
    print(f"Hóa đơn có giá trị cao nhất : {lon_nhat} VND")
    print(f"Hóa đơn có giá trị thấp nhất : {nho_nhat} VND")