# câu 1:
unit_price = float(input('nhập đơn giá sản phẩm: '))
quantity = int(input('nhập số lượng sản phẩm: '))
total_price = unit_price * quantity

if total_price >= 1000000:
    final_payment = total_price * 0.9
else:
    final_payment = total_price

print(f'tổng tiền ban đầu : {total_price:,.0f} VNĐ')
print(f'số tiền cuối cùng phải thanh toán: {final_payment:,.0f} VNĐ')
print('-' * 40)


# câu 2:
correct_password = '123456'
failed_attempts = 0
max_attempts = 3

while failed_attempts < max_attempts:
    input_password = input('nhập mật khẩu: ')
    if input_password == correct_password:
        print('đăng nhập thành công')
        break
    else:
        failed_attempts += 1
        if failed_attempts < max_attempts:
            print('mật khẩu sai, vui lòng nhập lại')
        else:
            print('tài khoản bị khóa')
        print('-' * 40)