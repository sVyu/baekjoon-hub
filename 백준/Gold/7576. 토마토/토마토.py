import sys
from collections import deque
input = sys.stdin.readline

def dfs(graph, que, inc_xy, m, n):
    nx, ny, day = que.popleft()
    for i in range(4):
        new_x, new_y = nx + inc_xy[i][0], ny + inc_xy[i][1]
        if 0 <= new_x < m and 0 <= new_y < n:
            if graph[new_y][new_x] == 0:
                graph[new_y][new_x] = day+1
                que.append([new_x, new_y, day+1])

def solve():
    m, n = map(int, input().split())
    graph = [list(map(int, input().split())) for _ in range(n)]
    que = deque()
    inc_xy = [[1,0], [0,1], [-1,0], [0,-1]]

    for y in range(n):
        for x in range(m):
            if graph[y][x] == 1:
                que.append([x, y, 1])

    while que:
        dfs(graph, que, inc_xy, m, n)

    max = 0
    for y in range(n):
        for x in range(m):
            if graph[y][x] == 0:
                print(-1)
                return
            elif max < graph[y][x] : max = graph[y][x]
    print(max-1)

solve()