"""Chương trình menu dòng lệnh báo cáo bán chạy FPT Shop. Chạy: python main.py"""
from ban_chay import make_sales, sales_report, add_sale, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - MẪU MÁY BÁN CHẠY =====")
    print("1. Xem báo cáo bán chạy")
    print("2. Thêm dòng bán")
    print("3. Đo bản cũ và bản mới")
    print("4. Thoát")


def main():
    """Vòng lặp menu dùng sales_report (bản mới)."""
    sales = make_sales()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                lines = sales_report(sales)
                if len(lines) == 0:
                    print("Chưa có dòng bán")
                else:
                    for i in range(len(lines)):
                        print(lines[i])
            case "2":
                model = input("Mã mẫu máy: ")
                qty = input("Số lượng: ")
                line_num = add_sale(sales, model, qty)
                print(f"Đã thêm dòng {line_num}")
            case "3":
                rows = benchmark()
                print("n | bản cũ (ms) | bản mới (ms)")
                for i in range(len(rows)):
                    n = rows[i][0]
                    ms1 = round(rows[i][1], 1)
                    ms2 = round(rows[i][2], 1)
                    print(f"{n} | {ms1} | {ms2}")
            case "4":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
