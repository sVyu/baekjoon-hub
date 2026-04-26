def solve():
    X = int(input())

    n, k = 0, 1
    while n+k < X:
        n += k
        k += 1

    gab = X-n
    print(f'{gab}/{k+1-gab}') if k % 2 == 0 else print(f'{k+1-gab}/{gab}')

solve()