# BT1  Khởi động - Tính tiền thanh toán 
# Yeu cau 1:
price =float(input("Nhap vao don gia cua 1 san pham: "))
quantity = int(input("Nhap vao so luong san pham can mua: "))

# Yeu cau 2:
total_money=price*quantity
# Yeu cau 3
if total_money >= 1000000:
    total_money=total_money*0.9
    print(f"So tien nguoi dung can thanh toan {total_money}")
else:
    print(f"So tien nguoi dung can thanh toan {total_money}")

# BT2 Vận dụng - Hệ thống đăng nhập bảo mật
password = '123456'
count =0
while True:
    pass_input=input("Nhap vao mat khau: ")
    if pass_input == password:
        print("Dang nhap thanh cong!")
        break
    else:
        print("Mật khẩu sai, vui lòng nhập lại!")
        count +=1
    if count >= 3:
        print("Tài khoản đã bị khóa!")
        break

# BT3 Nâng cao - Thống kê lô hàng nhập
total_product =0 
qty_product_success= 0
while True:
    qty_product = int(input("Nhap vao so luong thung hang: "))
    if qty_product < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif qty_product == 0:
        print("Ket thuc qua trinh!")
        break
    else:
        total_product += qty_product
        qty_product_success+=1
print(f"Tong so thung hang hop le da dem: {qty_product_success}")
print(f"Tổng số lượng sản phẩm thu được: {total_product}")
