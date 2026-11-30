from table import *
from recursion import *

def input_matrix():
    rows = int(input("Количество строк: "))
    columns = int(input("Количество столбцов: "))
    matrix = []
    for _ in range(rows):
        row = [int(part) for part in input("Строка таблицы: ").split()]
        while len(row) != columns:
            print(f"Нужно ровно {columns} чисел")
            row = [int(part) for part in input("Повторите строку: ").split()]
        matrix.append(row)
    return matrix

def print_matrix(matrix):
    for row in matrix:
        print(*row)

def main():
    matrix = input_matrix()
    print("Сумма строк:", row_sums(matrix))
    print("Сумма столбцов:", column_sums(matrix))

    size = int(input("Введите ненулевой положительный размер: "))
    print_matrix(diagonal_pattern(size))

    print("Исходная матрица:")
    print_matrix(matrix)

    print("Преобразованная матрица:")
    print_matrix(transform(matrix))

    print(f"{'n':>2} | {'recursive':>20} | {'iterative':>20} | equal")
    print("-" * 60)
    for n in range(21):
        rec = factorial(n)
        it = factorial_iter(n)
        print(f"{n:>2} | {rec:>20} | {it:>20} | {rec == it}")

if __name__ == "__main__":
    main()