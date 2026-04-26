mod = int(1e9) + 7

def mul_matrix(matrix_a, matrix_b):
    return_matrix = [[0] * 8 for _ in range(8)]
    for i in range(8):
        for j in range(8):
            for k in range(8):
                return_matrix[i][j] += matrix_a[i][k] * matrix_b[k][j]
            return_matrix[i][j] %= mod
    return return_matrix

def matrix_power_n(matrix: list, n: int):
    if n % 2 == 1:
        if n == 1:
            return matrix
        return mul_matrix(matrix, matrix_power_n(matrix, n - 1))
    else:
        matrix_power_half_n = matrix_power_n(matrix, n // 2)
        return mul_matrix(matrix_power_half_n, matrix_power_half_n)

def solve():
    D = int(input())
    A = [
        [0, 1, 1, 0, 0, 0, 0, 0],
        [1, 0, 1, 1, 0, 0, 0, 0],
        [1, 1, 0, 1, 1, 0, 0, 0],
        [0, 1, 1, 0, 1, 1, 0, 0],
        [0, 0, 1, 1, 0, 1, 1, 0],
        [0, 0, 0, 1, 1, 0, 0, 1],
        [0, 0, 0, 0, 1, 0, 0, 1],
        [0, 0, 0, 0, 0, 1, 1, 0],
    ]
    print(matrix_power_n(A, D)[0][0])

solve()