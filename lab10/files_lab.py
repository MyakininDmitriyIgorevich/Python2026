import table
import csv

def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        if not " ".join(file.readlines()):
            raise ValueError("Пустой файл")
        file.seek(0) # Возвращаемся в самую первую строку в файле
        first_line = file.readline().split()
        if len(first_line) != 2:
            raise ValueError("Строка 1: строго должна содержать кол-во строк и столбцов")
        row_count = int(first_line[0])
        column_count = int(first_line[1])
        if row_count <= 0 or column_count <= 0:
            raise ValueError("Строка 1: Кол-во строк и столбцов должны быть больше нуля")
        
        lines = file.readlines()
        if len(lines) != row_count:
            raise ValueError(f"Таблица не зафиксирована кол-ву строк ({len(lines)} != {row_count})")
        matrix = [[0] * column_count for _ in range(row_count)]
        for i in range(row_count):
            row = lines[i].split()
            if not row:
                raise ValueError(f"Строка {i + 2}: пустая строка")
            elif len(row) != column_count:
                raise ValueError(f"Строка {i + 2}: строка '{" ".join(row)}' не зафиксирована по кол-ву столбцов ({column_count})")
            matrix[i] = [int(column) for column in row]
        return matrix

def read_matrix_csv(path):
    with open(path, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        result = []
        for row in reader:
            if row: result.append([int(column) for column in row])
        return result

def write_matrix_csv(path, matrix):
    with open(path, "w", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(matrix)

def write_report(path, matrix):
    row_sums = table.row_sums(matrix)
    column_sums = table.column_sums(matrix)
    selected_sum = table.selected_sum(matrix)

    with open(path, "w", encoding="utf-8") as file:
        file.write(f"Суммы строк: {" ".join([str(row_sum) for row_sum in row_sums])}\n")
        file.write(f"Суммы столбцов: {" ".join([str(column_sum) for column_sum in column_sums])}\n")
        file.write(f"Результат варианта: {selected_sum}\n")