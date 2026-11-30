def row_sums(matrix):
    result = []
    for row in matrix:
        result.append(sum(row))
    return result

def column_sums(matrix):
    result = []
    if matrix == result:
        return result
    column_count = len(matrix[0])
    for column in range(column_count):
        result.append(sum([matrix[row][column] for row in range(len(matrix))]))
    return result

def diagonal_pattern(size):
    if size < 1:
        return []
    matrix = [[0] * size for _ in range(size)]
    for row in range(size):
        for column in range(size):
            if row < column:
                matrix[row][column] = 1
            elif row > column:
                matrix[row][column] = 2
            else:
                matrix[row][column] = 0
    return matrix

def transform(matrix):
    result = [row.copy() for row in matrix]
    for row in range(len(result)):
        for column in range(len(result[row])):
            if result[row][column] % 3 == 0:
                result[row][column] = 3
    return result