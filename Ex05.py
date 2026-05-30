choice = "c"
count = 1
total_income, income_count, income_target = 0, 0, 0


while choice != "K" and choice != "k":
    
    income = int(input(f"Khách hàng {count} - Nhập giá trị hóa đơn: "))
    total_income += income 
    income_count += 1
    if income >= 1000000:
        income_target += 1
    
    count += 1
    choice = input("Có muốn nhập tiếp không? (C/K): ")
    
    
    
print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý : {income_count} hóa đơn")
print(f"Số hóa đơn lớn (>= 1,000,000 VND) : {income_target} hóa đơn")
print(f"Tỷ lệ hóa đơn lớn đạt: {income_target/income_count * 100}% trên tổng số đơn hàng")