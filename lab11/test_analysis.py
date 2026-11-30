from analysis import *
import json

data = [
  {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
  {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
  {"id": 3, "userId": 10, "title": "Строки", "completed": True},
  {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
  {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
try: validate_todos(data)
except: assert False, "Обнаружена ошибка"
assert completion_counts(data) == {5: 2, 10: 2}
assert top_users({5: 2, 10: 2}) == [5, 10]
assert [user["id"] for user in data if user["completed"]] == [1, 3, 4, 5]

data.clear()
try: validate_todos(data)
except ValueError as value_error: print("validate_todos([]) ->", value_error)
else: assert False, "Ошибок не обнаружено"
assert completion_counts(data) == {}
assert top_users({}) == []
assert [user["id"] for user in data if user["completed"]] == []

data = [
  {"id": 1, "userId": 5, "title": "Ввод", "completed": False},
  {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
  {"id": 3, "userId": 10, "title": "Строки", "completed": False},
  {"id": 4, "userId": 10, "title": "Файлы", "completed": False},
  {"id": 5, "userId": 5, "title": "Списки", "completed": False}
]
try: validate_todos(data)
except: assert False, "Ошибок не обнаружено"
assert completion_counts(data) == {5: 0, 10: 0}
assert top_users({5: 0, 10: 0}) == []
assert [user["id"] for user in data if user["completed"]] == []

data = [
  {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
  {"id": 2, "userId": 5, "title": "Циклы", "completed": True},
  {"id": 3, "userId": 10, "title": "Строки", "completed": True},
  {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
  {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
try: validate_todos(data)
except: assert False, "Ошибок не обнаружено"
assert completion_counts(data) == {5: 3, 10: 2}
assert top_users({5: 3, 10: 2}) == [5, 10]
assert [user["id"] for user in data if user["completed"]] == [1, 2, 3, 4, 5]

data = [
  {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
  {"id": 2, "userId": 5, "title": "Циклы", "completed": True},
  {"id": 3, "userId": 10, "title": "Строки", "completed": True},
  {"id": 4, "userId": 2, "title": "Файлы", "completed": True},
  {"id": 5, "userId": 2, "title": "Функции", "completed": True},
  {"id": 6, "userId": 10, "title": "Коллекции", "completed": True},
]
try: validate_todos(data)
except: assert False, "Обнаружена ошибка"
assert completion_counts(data) == {2: 2, 5: 2, 10: 2}
assert top_users({2: 2, 5: 2, 10: 2}) == [2, 5, 10]
assert [user["id"] for user in data if user["completed"]] == [1, 2, 3, 4, 5, 6]

data = [
  {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
  {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
  {"id": 3, "userId": 10, "title": "Строки", "completed": True},
  {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
  {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
try: assert [user["id"] for user in select_tasks(data, 5, 'с')] == [5]
except: assert False, "Обнаружена ошибка"

try:
    assert select_tasks(data, 62, 'с') == []
    assert select_tasks(data, 5, 'к') == []
except: assert False, "Обнаружена ошибка"

data = 0
try: validate_todos(data)
except TypeError as type_error: print(type_error)
else: assert False, "Ошибок не обнаружено"

data = [
  {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
  {"id": 1, "userId": 5, "title": "Циклы", "completed": False},
  {"id": 3, "userId": 10, "title": "Строки", "completed": True},
  {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
  {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
try: validate_todos(data)
except ValueError as value_error: print(value_error)
else: assert False, "Ошибок не обнаружено"

data = [
  {"id": 1, "title": "Ввод", "completed": True},
  {"id": 2, "title": "Циклы", "completed": False},
  {"id": 3, "title": "Строки", "completed": True},
  {"id": 4, "title": "Файлы", "completed": True},
  {"id": 5, "title": "Списки", "completed": True}
]
try: validate_todos(data)
except KeyError as key_error: print(key_error)
else: assert False, "Ошибок не обнаружено"

data = [
  {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
  {"id": 2, "userId": 5, "title": "Циклы", "completed": "false"},
  {"id": 3, "userId": 10, "title": "Строки", "completed": True},
  {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
  {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
try: validate_todos(data)
except TypeError as type_error: print(type_error)
else: assert False, "Ошибок не обнаружено"

data = [
  {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
  {"id": True, "userId": 5, "title": "Циклы", "completed": False},
  {"id": 3, "userId": 10, "title": "Строки", "completed": True},
  {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
  {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
try: validate_todos(data)
except TypeError as type_error: print(type_error)
else: assert False, "Ошибок не обнаружено"

data = [
  {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
  {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
  {"id": 3, "userId": 10, "title": "Строки", "completed": True},
  {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
  {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
text = json.dumps(data, ensure_ascii=False, indent=2)
restored = json.loads(text)
assert data == restored
print("Базовые проверки пройдены")