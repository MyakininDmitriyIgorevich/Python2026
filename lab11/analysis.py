def validate_todos(data):
    if not isinstance(data, list):
        raise TypeError("Неизвестные данные")
    if not data:
        raise ValueError("Пустые данные")
    seen = set()
    for user in data:
        if not ("id" and "userId" and "title" and "completed") in user.keys():
            raise KeyError("'id', 'userId', 'title', 'completed' отсутствуют")

        if (type(user["id"]) is not int or type(user["userId"]) is not int):
            raise TypeError("'id, userId' должны быть числом")
        if type(user["title"]) is not str:
            raise TypeError("'title' должен быть строкой")
        if type(user["completed"]) is not bool:
            raise TypeError("'completed' должен быть логическим")

        if (user["id"] or user["userId"]) <= 0:
            raise ValueError("'id, userId' должен быть больше нуля")
        if not user["title"].strip():
            raise ValueError("'title' должен быть непустым")
        if user["id"] in seen:
            raise ValueError("'id' должен быть уникальным")

        seen.add(user["id"])
        
def completion_counts(todos):
    result = {}
    for user in todos:
        result[user["userId"]] = result.get(user["userId"], 0) + (1 if user["completed"] else 0)
    return result

def top_users(counts):
    return [] if all(counts[key] == 0 for key in counts) else sorted(counts, key=counts.get, reverse=True)

def select_tasks(todos, user_id, parameter):
    if not parameter.strip():
        raise ValueError("Параметр должен быть непустой строкой")

    prefix = parameter.strip().casefold()
    tasks = [todo for todo in todos if todo["userId"] == user_id]
    return [task for task in tasks if task["title"].casefold().startswith(prefix)]