from to_do_task_manager import QuanLyNhiemVu, NhiemVu
from to_do_data_handler import save_task_data, load_task_data
import datetime
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("\nNhấn 'Enter' để tiếp tục..")

def to_do_menu():
    while True:
        clear()
        print("< = TO-DO LIST = >")
        print('-' * 20)
        print("1. Thêm nhiệm vụ")
        print('-' * 20)
        print("2. Hiện thị danh sách nhiệm vụ")
        print('-' * 20)
        print("3. Cập nhật trạng thái nhiệm vụ")
        print('-' * 20)
        print("4. Xóa nhiệm vụ")
        print('-' * 20)
        print("5. Tìm kiếm nhiệm vụ")
        print('-' * 20)
        print("6. Thoát")
        print('-' * 20)
        print("7. Xem thống kê nhiệm vụ")
        try:
            pick_chuc_nang = int(input("Nhập số chức năng cần thiết: "))
        except ValueError:
            print("Lỗi: chỉ nhập số")
            continue
        print('=' * 20)
        if pick_chuc_nang == 1:
            NhiemVu.add_new_task()
        elif pick_chuc_nang == 2:
            NhiemVu.show_every_task()
        elif pick_chuc_nang == 3:
            NhiemVu.update_status_task()
        elif pick_chuc_nang == 4:
            NhiemVu.delete_task()
        elif pick_chuc_nang == 5:
            NhiemVu.search_task()
        elif pick_chuc_nang == 6:
            print("Đang thoát...")
            break
        elif pick_chuc_nang == 7:
            NhiemVu.stats_task()
        else:
            print("Lỗi: chỉ nhập từ 1 - 7")
            continue

        pause()

def main_menu():
    while True:
        clear()
        print("< = MENU CHÍNH = >")
        print("1. Quản Lý Nhiệm Vụ")
        print("2. Thoát")
        try:
            pick_chuc_nang = int(input("Chọn chức năng: "))
        except ValueError:
            print("Lỗi: chỉ nhập số")
            continue
        if pick_chuc_nang == 1:
            to_do_menu()
        elif pick_chuc_nang == 2:
            print("Thoát chương trình...")
            break
        else:
            print("Lỗi: chỉ nhập từ 1 - 2")
            pause()

if __name__ == "__main__":
    main_menu()