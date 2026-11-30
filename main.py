"""Chương trình menu dòng lệnh sổ đơn The Coffee House. Chạy: python main.py"""
from bao_cao_ca import DRINKS, SAMPLE_ORDERS, make_orders, report_fast, add_order, find_order, benchmark, next_code

SIZES = (5000, 10000, 20000)



def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THE COFFEE HOUSE HỒ CON RÙA - SỔ ĐƠN =====")
    print("1. Ghi đơn mới")
    print("2. Báo cáo cuối ca")
    print("3. Tra cứu đơn")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")
    print("===============================================")


def add_menu(orders):
    """Chức năng 1: in thực đơn đánh số, hỏi số thứ tự món và số ly; in đơn mới hoặc "Lỗi: <thông báo>"."""
    for idx, item in enumerate(DRINKS, start=1):
        print(f"{idx}. {item}")

    drink = input("Chọn món: ").strip()
    cups = input("Số ly: ").strip()

    try:
        order = add_order(orders, drink, cups)
        print(f"Đã ghi: {order[0]}: {order[2]} ly {order[1]}.")
    except ValueError as e:
        print(f"Lỗi: {e}")

    

def report_menu(orders):
    """Chức năng 2: báo cáo bằng report_fast với top = 3."""

    total, count, best, best_cups, recent = report_fast(orders, 3)

    print(f"Tổng: {total} ly, {count} món.")

    if best is None:
        print("Bán chạy nhất: Không có đơn hàng.")
    else:
        print(f"Bán chạy nhất: {best} ({best_cups} ly).")

    print(f"3 đơn gần nhất: {', '.join(recent)}.")

def find_menu(orders):
    """Chức năng 3: tìm đơn hàng theo mã."""
    code = input("Nhập mã đơn cần tìm: ").strip()

    order = find_order(orders, code)

    if order is not None:
        print(f"Mã đơn: {order[0]}")
        print(f"Tên món: {order[1]}")
        print(f"Số ly: {order[2]}")
    else:
        print("Không tìm thấy đơn hàng.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian bản cũ và bản mới với n = 5.000, 10.000, 20.000."""

    results = benchmark(SIZES)

    print("\n===== SO SÁNH TỐC ĐỘ =====")
    print(f"{'Số đơn':<12}{'Bản cũ (ms)':<18}{'Bản mới (ms)':<18}")

    for n, slow_time, fast_time in results:
        print(f"{n:<12}{slow_time:<18.3f}{fast_time:<18.3f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    while True:
        show_menu()

        choice = input("Mời nhập lựa chọn của bạn: ").strip()

        match choice:
            case "1":
                add_menu(SAMPLE_ORDERS)
            case "2":
                report_menu(SAMPLE_ORDERS)
            case "3":
                find_menu(SAMPLE_ORDERS)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã chốt ca. Hẹn gặp lại!")
                break
            case _:
                print("Lỗi phải chọn từ 1-5")



if __name__ == "__main__":
    main()
