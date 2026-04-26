def solve():
    N, M, K = map(int, input().split())
    if N+M-1 > K:
        print("NO")
    else:
        print("YES")
        for x in range(N):
            for y in range(M):
                print(x+y+1, end=' ')
            print()

solve()