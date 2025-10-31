import json

def save_task_data(file_name, data):
    with open(file_name, 'w', encoding='utf-8') as file_contact:
        json.dump(data, file_contact, ensure_ascii=False, indent=4)

def load_task_data(file_name):
    try:
        with open(file_name, 'r', encoding='utf-8') as file_contact:
            return json.load(file_contact)
    except FileNotFoundError:
        return []