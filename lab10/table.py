def row_sums(matrix: list[list[int]]) -> list[int]:
    result = []
    for row in matrix:
        result.append(sum(row))
    return result

def column_sums(matrix: list[list[int]]) -> list[int]:
    result = []
    if matrix == result:
        return result
    column_count = len(matrix[0])
    for column in range(column_count):
        result.append(sum([matrix[row][column] for row in range(len(matrix))]))
    return result

def selected_sum(matrix: list[list[int]]) -> int:
    if not matrix or not len(matrix):
        return 0
    return sum(matrix[-1])