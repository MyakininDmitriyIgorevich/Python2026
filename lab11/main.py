from analysis import *
from fetch_profile import *

def main():
    try:
        with open("todos.json", "r", encoding="utf-8") as file:
            data = json.load(file)
            validate_todos(data)
            counts = completion_counts(data)
            print("completion_counts():", counts)
            print("top_users():", top_users(counts))

        with open("leaders.json", "w", encoding="utf-8") as file:
            leaders = [user for user in data if user["completed"]]
            json.dump(leaders, file, ensure_ascii=False, indent=2)
            
        with open("selected.json", "w", encoding="utf-8") as file:
            selected_tasks = select_tasks(data, 5, "с")
            print("selected_tasks():", selected_tasks)
            json.dump(selected_tasks, file, ensure_ascii=False, indent=2)
    
        profile_type = int(input("\n1 - сеть\n2 - локальный пример\nВыберите источник профиля: "))
        if profile_type == 1:
            update_network_profile()
        elif profile_type == 2:
            update_local_profile()

    except TypeError as type_error:
        print(f"Ошибка преобразования типа: {type_error}")
    except ValueError as value_error:
        print(value_error)
    except KeyError as key_error:
        print(key_error)
    except FileNotFoundError as file_error:
        print(f"Файл '{file_error.filename}' не найден")
    except json.JSONDecodeError as json_error:
        print(f"Ошибка декодирования JSON: {json_error}")
    except UnicodeError as unicode_error:
        print(f"Ошибка кодировки файла: {unicode_error}")
        
if __name__ == "__main__":
    main()