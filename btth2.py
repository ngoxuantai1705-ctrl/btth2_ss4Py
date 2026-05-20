# Chuong trinh quan ly va thong ke doanh thu tuan - Rikkei Store

# Khoi tao cac bien 
total_revenue = 0
target_days_count = 0

# Vong lap chay dung 7 lan de nhap doanh thu hang ngay
for i in range(1, 8):
    # Nhap doanh thu hang ngay (daily_revenue)
    daily_revenue = int(input(f"Nhap doanh thu Ngay {i}: "))

    # Tich luy tong doanh thu
    total_revenue = total_revenue + daily_revenue

    # Dem so ngay dat muc tieu tu 5,000,000 VND tro len
    if daily_revenue >= 5000000:
        target_days_count = target_days_count + 1

# Tinh doanh thu trung binh (average_revenue)
average_revenue = total_revenue // 7

# In bao cao ra man hinh
print("\n--- BAO CAO DOANH THU TUAN RIKKEI STORE ---")
print(f"Tong doanh thu ca tuan: {total_revenue} VND")
print(f"Doanh thu trung binh moi ngay: {average_revenue} VND")
print(f"So ngay dat doanh thu muc tieu (>= 5,000,000 VND): {target_days_count} ngay")