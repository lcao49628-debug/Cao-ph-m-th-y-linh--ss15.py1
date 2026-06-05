# Số lượng sản phẩm trong kho ban đầu
inventory_stock = 100
# Tổng doanh thu ban đầu
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock

    inventory_stock += amount

    print(f"Nhập thành công: {amount}")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    if quantity > inventory_stock:
        print("không đủ hàng trong kho")
        return False
    return True

def calculate_final_price(quantity, price):
    sum_amount = quantity * price

    discount  = 0 
    if sum_amount >= 1000:
        discount  = sum_amount * 0.1
    after_discount  = sum_amount - discount 
    vat = after_discount * 0.8

    final_total = after_discount + discount

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: {price}")
    print(f"Tạm tính: {sum_amount}")
    print(f"Giảm giá (10%): {discount}")
    print(f"Thuế VAT (8%): {vat}")
    print(f"Tổng thanh toán: {final_total}")
    print("Đã bán thành công!")

    return final_total

def print_report():
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock}")
    print(f"Tổng doanh thu: {total_revenue}")

while True:
    print("""
        ========== TECHSTORE MANAGEMENT SYSTEM ==========
            1. Nhập thêm hàng vào kho
            2. Bán hàng (Tính toán hóa đơn)
            3. Xem báo cáo tổng quan
            4. Thoát chương trình
        =================================================
            Chọn chức năng (1-4):

""")
    
    choice = int(input("Mời bạn nhập lựa chọn:"))

    match choice:
        case 1:
            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm:"))
                if amount <=0:
                    print("Số lượng phải lớn hơn 0")
                    continue
                add_stock(amount)
            except ValueError:
                print("nhập đúng kiểu dữ liệu số")

        case 2:
            try:
                quantity = int(input("Nhập số lượng sản phẩm:"))
                price = float(input("Nhập đơn giá: "))

                if quantity <= 0 or price <= 0:
                    print("Số lượng phải lớn hơn 0")
                    continue
                if not process_sale(quantity):
                    continue
                total = calculate_final_price(
                    quantity,
                    price
                )
                inventory_stock -= quantity
                total_revenue += total
            except ValueError:
                print("Nhập kiểu dữu liệu là số")
        case 3:
            print_report()
        case 4:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")