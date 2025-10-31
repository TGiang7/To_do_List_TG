from to_do_data_handler import save_task_data, load_task_data
import datetime
class QuanLyNhiemVu:
    def __init__(self, title_task, status_task, task, time_added):
        self.title_task = title_task
        self.status_task = status_task
        self.task = task
        self.time_added = time_added
    def task_information(self):
        print("\n< - Cụ thể nhiệm vụ - >")
        print(f"Nhiệm vụ: {self.title_task}")
        print('-' * 20)
        print(f"Trạng thái: {self.status_task}")
        print('-' * 20)
        print(self.task)
        print('-' * 20)
        print(f"Thời gian thêm: {self.time_added}")
     
    def task_doing(self):
        return {
            'title_task': self.title_task,
            'status_task': self.status_task,
            'task': self.task,
            'time_added': self.time_added
        }
    @staticmethod
    def show_task(to_do_list):
        if not to_do_list:
            print("Không có nhiệm vụ!")
            return
        else:
            for i, new_task in enumerate(to_do_list):
                print(f"{i+1}) {new_task['title_task']} | {new_task['status_task']}")

class NhiemVu:
    @staticmethod
    def add_new_task():
        print("\n<= Thêm nhiệm vụ =>")
        print('-' * 20)
        title_task = input("Tiêu đề nhiệm vụ: ")
        print('-' * 20)
        task = input("Cụ thể nhiệm vụ: ")
        time_added = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status_task = "pending"
        new_task = QuanLyNhiemVu(title_task, status_task, task, time_added)
        to_do_list = load_task_data('to_do.json')
        to_do_list.append(new_task.task_doing())
        save_task_data('to_do.json', to_do_list)
        print("\nĐã thêm nhiệm vụ!")
    @staticmethod
    def show_every_task():
        print("\n< -- Nhiệm vụ hiện tại -- >")
        to_do_list = load_task_data('to_do.json')
        QuanLyNhiemVu.show_task(to_do_list)
    @staticmethod
    def update_status_task():
        to_do_list = load_task_data('to_do.json')
        if not to_do_list:
            print("Không có nhiệm vụ")
            return
        
        QuanLyNhiemVu.show_task(to_do_list)
        try:
            print("\n <= Cập nhật nhiệm vụ =>")
            index_task = int(input("Nhập số thứ tự nhiệm vụ để cập nhật: ")) - 1
            if 0 <= index_task < len(to_do_list):
                new_task_status = input("Trạng thái mới là (pending/in progress/done): ").lower()
                to_do_list[index_task]['status_task'] = new_task_status
                save_task_data('to_do.json', to_do_list)
                print("Cập nhật thành công!")
            else:
                print("Lỗi: số thứ tự không hợp lệ")
        except ValueError:
                print("Lỗi: chỉ nhập số")
    @staticmethod
    def delete_task():
        to_do_list = load_task_data('to_do.json')
        if not to_do_list:
            print("Không có nhiệm vụ")
            return
        
        QuanLyNhiemVu.show_task(to_do_list)
        try:
            print("\n < = Xóa nhiệm vụ = >")
            index_task = int(input("Nhập số thứ tự nhiệm vụ cần xóa: ")) - 1
            if 0 <= index_task < len(to_do_list):
                to_do_list.pop(index_task)
                save_task_data('to_do.json', to_do_list)
                print("Đã xóa thành công!")
            else:
                print("Lõi: số thứ tự không hợp lệ")
        except ValueError:
            print("Lỗi: chỉ nhập số")
    @staticmethod
    def search_task():
        to_do_list = load_task_data('to_do.json')
        if not to_do_list:
            print("Không có nhiệm vụ")
            return
        
        QuanLyNhiemVu.show_task(to_do_list)
        try:
            print("\n <= Tìm và xem cụ thể nhiệm vụ =>")
            index_task = int(input("Nhập số thứ tự nhiệm vụ cần xem cụ thể: ")) - 1
            if 0 <= index_task < len(to_do_list):
                info_task_search = to_do_list[index_task]
                print(info_task_search['title_task'])
                print('=' * 20)
                print(info_task_search['task'])
                print('=' * 20)
                print(info_task_search['status_task'])
                print('=' * 20)
                print(info_task_search['time_added'])
            else:
                print("Lỗi: số thứ tự không hợp lệ")
        except ValueError:
            print("Lỗi: chỉ nhập số")
    @staticmethod
    def stats_task():
        to_do_list = load_task_data('to_do.json')
        if not to_do_list:
            print("Không có nhiệm vụ")
            return
        
        QuanLyNhiemVu.show_task(to_do_list)
        if not to_do_list:
            print("Không có nhiệm vụ")
        else:
            pending_count = 0
            in_progress_count = 0
            done_count = 0
            for new_task in to_do_list:
                if new_task['status_task'] == "pending":
                    pending_count += 1
                elif new_task['status_task'] == "in progress":
                    in_progress_count += 1
                elif new_task['status_task'] == "done":
                    done_count += 1
            
            print("\n< = Thống kê nhiệm vụ = >")
            print(f"Chưa giải quyết (pending): {pending_count}")
            print('-' * 20)
            print(f"Đang trong quá trình làm nhiệm vụ (in progress): {in_progress_count}")
            print('-' * 20)
            print(f"Đã hoàn thành (done): {done_count}")
