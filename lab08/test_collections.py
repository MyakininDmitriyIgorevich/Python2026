from collections_lab import *

assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert all_topics(["python", "sql", "python"], ["sql", "git"]) == ["git", "python", "sql"]
assert common_topics(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
assert all_topics(["python", "sql", "python"], []) == ["python", "sql"]
assert common_topics(["python", "sql", "python"], []) == []
example = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]
snapshot = [record.copy() for record in example]
assert totals_by_category(example) == {"основное": 7, "дополнительное": 2}
assert titles_in_category(example, "основное") == ["A", "C"]
assert titles_in_category(example, "нет") == []
assert titles_in_category([], "основное") == []
assert example == snapshot
print("Базовые проверки пройдены")