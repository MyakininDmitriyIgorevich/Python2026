from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, read_matrix_csv, write_matrix_csv

with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]
    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]
    print("Проверка чтения пройдена")

    try: path.write_text("", encoding="utf-8"), read_matrix(path)
    except ValueError as value_error: print(value_error)
    else: assert False, "Ошибка не обнаружена"

    try: path.write_text("0 3", encoding="utf-8"), read_matrix(path)
    except ValueError as value_error: print(value_error)
    else: assert False, "Ошибка не обнаружена"

    try: path.write_text("1 2\n1\n", encoding="utf-8"), read_matrix(path)
    except ValueError as value_error: print(value_error)
    else: assert False, "Ошибка не обнаружена"

    try: path.write_text("1 2\n1 x\n", encoding="utf-8"), read_matrix(path)
    except ValueError as value_error: print(value_error)
    else: assert False, "Ошибка не обнаружена"

    try: path.write_text("1 1\n2\n3", encoding="utf-8"), read_matrix(path)
    except ValueError as value_error: print(value_error)
    else: assert False, "Ошибка не обнаружена"

    try: read_matrix("")
    except FileNotFoundError: print("Не удалось найти файл matrix.txt")
    else: assert False, "Ошибка не обнаружена"

    pcsv = Path(directory) / "matrix.csv"
    matrix = [[1, -2, 3], [4, 0, -6]]
    write_matrix_csv(pcsv, matrix)
    assert read_matrix_csv(pcsv) == matrix

print("Базовые проверки пройдены")