import sys
input = sys.stdin.readline

def solve():
    graph = [[0] * 100 for _ in range(100)]

    n, m = map(int, input().split())
    for _ in range(n):
        x1, y1, x2, y2 = map(int, input().split())
        for y in range(y1-1, y2):
            for x in range(x1-1, x2):
                graph[y][x] += 1

    ans = 0
    for y in range(100):
        for x in range(100):
            if graph[y][x] > m:
                ans += 1
    print(ans)

solve()