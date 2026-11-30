from files_lab import *

def read_positive_integer():
    number = 0
    while number < 1:
        try:
            number = int(input("Введите целое число: "))
        except ValueError:
            print("Нужно ввести целое число")
        else:
            if number < 1:
                print("Число должно быть больше нуля")
    return number


def main():
    print(read_positive_integer())

    file_name = "matrix.txt"
    try:
        matrix = read_matrix(file_name)
    except ValueError as value_error:
        print(value_error)
    except OSError as os_error:
        print(os_error)
    except FileNotFoundError:
        print(f"Не удалось найти файл '{file_name}'")
    except UnicodeError:
        print(f"Не удалось прочитать файл '{file_name}' с кодировкой utf-8")
    else:
        write_report("report.txt", matrix)

if __name__ == "__main__":
    main()