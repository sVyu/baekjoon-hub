import sys
from collections import deque
input = sys.stdin.readline

def map_bfs(graph, check_graph, que, inc_xy, n):
    nx, ny = que.popleft()
    for i in range(4):
        new_x, new_y = nx + inc_xy[i][0], ny + inc_xy[i][1]
        if 0 <= new_x < n and 0 <= new_y < n:
            if graph[new_y][new_x] == 1 and check_graph[new_y][new_x] == 0:
                check_graph[new_y][new_x] = 1
                que.append([new_x, new_y])

def solve():
    n = int(input())
    graph = [list(map(int, input().rstrip())) for _ in range(n)]
    check_graph = [[0] * n for _ in range(n)]
    que = deque()
    area_list = []
    inc_xy = [[1,0], [0,1], [-1,0], [0,-1]]

    for y in range(n):
        for x in range(n):
            if graph[y][x] == 1 and check_graph[y][x] == 0:
                que.append([x, y])
                check_graph[y][x] = 1

                area = 0
                while que :
                    map_bfs(graph, check_graph, que, inc_xy, n)
                    area += 1
                # print(area)
                area_list.append(area)

    print(len(area_list), *sorted(area_list), sep='\n')
             
solve()