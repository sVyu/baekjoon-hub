import sys
from collections import deque
input = sys.stdin.readline

def move_bfs(graph, que, n, m, plus_x, plus_y):
    global result
    nx, ny, move_count, wall_distroy_val = que.popleft()
    # print(nx, ny, move_count, wall_distroy_val)
    move_count += 1

    for i in range(4):
        new_x, new_y = nx + plus_x[i], ny + plus_y[i]
        if 0 <= new_x < n and 0 <= new_y < m:
            # print(new_x, new_y)
            if new_x == n-1 and new_y == m-1:
                result = move_count
                que.clear()
                return
            # 빈 공간
            if graph[new_x][new_y] == 0:
                graph[new_x][new_y] = move_count * wall_distroy_val
                que.append([new_x, new_y, move_count, wall_distroy_val])
            # 벽인 경우, 한 번도 벽을 부순적 없으면 distroy
            elif graph[new_x][new_y] == 1:
                if wall_distroy_val == 1:
                    que.append([new_x, new_y, move_count, -1])
            # 벽을 부수면서 왔던 칸에 벽을 부수지 않고 도착한 경우 (단, 여기서 도착한 칸은 벽이 아님)
            elif graph[new_x][new_y] < 0:
                if wall_distroy_val == 1:
                    graph[new_x][new_y] = move_count * 1
                    que.append([new_x, new_y, move_count, 1])
    # print("move_count :", move_count)

def solve():
    n, m = map(int, input().split())
    graph = [list(map(int, input().rstrip())) for _ in range(n)]
    # nx, ny, move_count, wall_distroy_val(1 : yet, -1 : done)
    que = deque([[0, 0, 1, 1]])

    plus_x = [1, 0, -1, 0]
    plus_y = [0, 1, 0, -1]

    global result
    result = -1

    if n == 1 and m == 1: print(1)
    else:
        graph[0][0] = 2
        while que:
            move_bfs(graph, que, n, m, plus_x, plus_y)
            # print(que)
        print(result)

solve()