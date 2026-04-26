# 참고 : https://www.acmicpc.net/blog/view/28
mod = int(1e9)+7

def matrix_mul(matrix_a, matrix_b):
    matrix_return = [[0, 0], [0, 0]]
    for x in range(2):
        for y in range(2):
            for k in range(2):
                matrix_return[x][y] += matrix_a[x][k] * matrix_b[k][y]

            matrix_return[x][y] %= mod

    # for x in range(2):
    #     print(matrix_return[x])
    # print()

    return matrix_return

def solve():
    n = int(input())

    ans = [[1, 0], [0, 1]] # 단위 행렬 E
    a = [[1, 1], [1, 0]]

    while n > 0:
        if n % 2 == 1:
            ans = matrix_mul(ans, a)

        a = matrix_mul(a, a)
        n //= 2

    print(ans[0][1])

solve()