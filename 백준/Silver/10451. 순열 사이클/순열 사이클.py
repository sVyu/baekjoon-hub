for _ in range(int(input())):
    N = int(input())
    ns = [0] + list(map(int, input().split()))
    visited = [False]*(N+1)

    ans = 0
    for i in range(1, N+1):
        if not visited[i]:
            ans += 1
            visited[i] = True
            v = ns[i]
            while v != i:
                visited[v] = True
                v = ns[v]

    print(ans)