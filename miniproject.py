def show_main_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ =====")
    print("1. Xem danh sách đơn hàng")
    print("2. Tạo mới đơn hàng (Check-in đơn hàng)")
    print("3. Cập nhật trạng thái thanh toán")
    print("4. Tính tổng doanh thu và Chiết khấu doanh nghiệp")
    print("5. Thoát chương trình")
    print("===========================================")

def show_orders(orders_list):
    print("\n--- DANH SÁCH ĐƠN HÀNG ---")
    if not orders_list:
        print("Hệ thống hiện chưa có đơn hàng nào.")
        return
        
    print(f"{'STT':<4} | {'MÃ ĐƠN':<8} | {'TÊN ĐẠI LÝ':<20} | {'GIÁ TRỊ (VND)':<15} | {'TRẠNG THÁI'}")
    print("-" * 65)
    for index, order in enumerate(orders_list, start=1):
        print(f"{index:<4} | "
              f"{order['id']:<8} | "
              f"{order['agent_name']:<20} | "
              f"{order['total_amount']:<15,} | "
              f"{order['status']}")

def create_order(orders_list):
    print("\n--- TẠO MỚI ĐƠN HÀNG ---")
    
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()
        if not order_id:
            print("[Lỗi]: Mã đơn hàng không được để trống!")
            continue
            
        target_id = order_id.upper()
        is_duplicate = False
        for order in orders_list:
            if order["id"].strip().upper() == target_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống!")
            return
        break

    while True:
        agent_name = input("Nhập tên đại lý: ").strip()
        if not agent_name:
            print("[Lỗi]: Tên đại lý không được để trống!")
            continue
        break

    while True:
        try:
            total_amount = float(input("Nhập giá trị đơn hàng (VND): "))
            if total_amount <= 0:
                print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0!")
                continue
            break
        except ValueError:
            print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0!")

    new_order = {
        "id": order_id.upper(),
        "agent_name": agent_name,
        "total_amount": total_amount,
        "status": "Unpaid"
    }
    orders_list.append(new_order)
    print(f"[Thành công]: Đơn hàng {new_order['id']} đã được thêm vào hệ thống với trạng thái CHƯA THANH TOÁN.")

def update_payment_status(orders_list):
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    if not orders_list:
        print("Hệ thống hiện chưa có đơn hàng nào để cập nhật.")
        return

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()
    target_id = order_id.upper()
    
    found_index = -1
    for i in range(len(orders_list)):
        if orders_list[i]["id"].strip().upper() == target_id:
            found_index = i
            break
            
    if found_index == -1:
        print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã {target_id}!")
        return
        
    target_order = orders_list[found_index]
    if target_order["status"] == "Paid":
        print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó!")
        return
        
    target_order["status"] = "Paid"
    print(f"[Thành công]: Đơn hàng {target_order['id']} đã được cập nhật trạng thái ĐÃ THANH TOÁN.")

def calculate_financials(orders_list):
    print("\n--- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ---")
    
    total_revenue = 0.0
    for order in orders_list:
        if order["status"] == "Paid":
            total_revenue += order["total_amount"]
            
    if total_revenue >= 100000000:
        discount_rate = 0.05
    else:
        discount_rate = 0.0
        
    discount_amount = total_revenue * discount_rate
    
    print(f"Tổng doanh thu thực tế (Đã thanh toán): {total_revenue:,} VND")
    print(f"Chiết khấu doanh nghiệp áp dụng     : {discount_amount:,} VND")
    print(f"Doanh thu thuần sau chiết khấu      : {total_revenue - discount_amount:,} VND")

def main():
    orders_list = [
        {"id": "HD01", "agent_name": "Dai Ly Chinh", "total_amount": 60000000.0, "status": "Paid"},
        {"id": "HD02", "agent_name": "Dai Ly Mien Tay", "total_amount": 50000000.0, "status": "Unpaid"},
        {"id": "HD03", "agent_name": "Dai Ly Chinh", "total_amount": 45000000.0, "status": "Paid"}
    ]
    
    while True:
        show_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                show_orders(orders_list)
            case "2":
                create_order(orders_list)
            case "3":
                update_payment_status(orders_list)
            case "4":
                calculate_financials(orders_list)
            case "5":
                print("Cảm ơn vận hành viên đã sử dụng hệ thống!")
                break
            case _:
                print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")

main()