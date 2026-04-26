import sys
from collections import deque
input = sys.stdin.readline

def tomato_bfs(que, check_graph, graph, inc_xyz, h, n, m):
    nh, nn, nm = que.popleft()
    graph[nh][nn][nm] = 1
    for i in range(6):
        new_h, new_n, new_m = nh + inc_xyz[i][2], nn + inc_xyz[i][1], nm + inc_xyz[i][0]
        # print(new_h, new_n, new_m)
        if 0 <= new_h < h and 0 <= new_n < n and 0 <= new_m < m :
            if graph[new_h][new_n][new_m] == 0 and check_graph[new_h][new_n][new_m] == 0:
                que.append([new_h, new_n, new_m])
                check_graph[new_h][new_n][new_m] = 1

def solve():
    m, n, h = map(int, input().split())
    tomato_graph = [[list(map(int, input().split())) for _ in range(n)] for _ in range(h)]
    check_graph = [[[0]*m for _ in range(n)] for _ in range(h)]
    # print(tomato_graph)

    que = deque()
    inc_xyz = [[1,0,0], [0,1,0], [-1,0,0], [0,-1,0], [0,0,1], [0,0,-1]]
    # print(inc_xyz)

    # 처음 0일차
    day = 0
    for z in range(h):
        for y in range(n):
            for x in range(m):
                if tomato_graph[z][y][x] == 1:
                    # print("zyx :", z, y, x)
                    que.append([z, y, x])
    for _ in range(len(que)): tomato_bfs(que, check_graph, tomato_graph, inc_xyz, h, n, m)

    # 1일차부터 닿을 수 있는 모든 토마토가 다 익을 때까지
    while que:
        # len_que = len(que)
        # print(len_que)
        for i in range(len(que)): tomato_bfs(que, check_graph, tomato_graph, inc_xyz, h, n, m)
        day += 1

    # 안 익은 토마토가 있으면 -1
    for z in range(h):
        for y in range(n):
            for x in range(m):
                if tomato_graph[z][y][x] == 0:
                    return -1
    return day

print(solve())