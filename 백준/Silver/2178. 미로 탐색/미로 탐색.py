import sys
from collections import deque
input = sys.stdin.readline

def bfs(graph, que, inc_xy, n, m):
    nx, ny, step = que.popleft()
    for i in range(4):
        new_x, new_y = nx + inc_xy[i][0], ny + inc_xy[i][1]
        # print(new_x, new_y)
        if 0 <= new_x < m and 0 <= new_y < n and graph[new_y][new_x] == 1:
                que.append([new_x, new_y, step+1])
                graph[new_y][new_x] = step+1

def solve():
    n, m = map(int, input().split())
    graph = [list(map(int, input().rstrip())) for _ in range(n)]
    check_graph = [[0] * m for _ in range(n)]
    graph[0][0] = 0
    # print(graph)
    que = deque()

    que.append([0, 0, 1])
    inc_xy = [[1,0], [0,1], [-1,0], [0,-1]]
    while que: bfs(graph, que, inc_xy, n, m)

    # for i in range(n):
    #     print(graph[i])
    print(graph[n-1][m-1])

solve()