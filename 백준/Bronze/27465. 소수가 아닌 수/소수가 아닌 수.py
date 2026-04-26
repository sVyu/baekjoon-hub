def solve():
    N = int(input())
    if N < 10:
        print(N+11 if N % 2 == 1 else N+12)
    else:
        print(N+1 if N % 2 == 1 else N)

solve()