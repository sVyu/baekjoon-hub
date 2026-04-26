import sys
from collections import deque
input = sys.stdin.readline

def bfs(que, graph, check_graph, inc_x, inc_y, shape, n, m):
    x, y = que.popleft()
    if shape == '-':
        for plus_x, plus_y in inc_x:
            new_x, new_y = x + plus_x, y + plus_y
            if 0 <= new_y < n and 0 <= new_x < m:
                if graph[new_y][new_x] == shape and check_graph[new_y][new_x] == False:
                    que.append([new_x, new_y])
                    check_graph[new_y][new_x] = True
    else: # '|'
        for plus_x, plus_y in inc_y:
            new_x, new_y = x + plus_x, y + plus_y
            if 0 <= new_y < n and 0 <= new_x < m:
                if graph[new_y][new_x] == shape and check_graph[new_y][new_x] == False:
                    que.append([new_x, new_y])
                    check_graph[new_y][new_x] = True

def solve():
    n, m = map(int, input().split())
    graph = [list(input().rstrip()) for _ in range(n)]
    check_graph = [[False]*m for _ in range(n)]
    inc_x, inc_y = [[1, 0], [-1, 0]], [[0, 1], [0, -1]]
    # print(graph)

    cnt = 0
    que = deque()
    for y in range(n):
        for x in range(m):
            if check_graph[y][x] == False:
                que.append([x, y])
                shape = graph[y][x]
                cnt += 1

                while que:
                    bfs(que, graph, check_graph, inc_x, inc_y, shape, n, m)

    print(cnt)

solve()