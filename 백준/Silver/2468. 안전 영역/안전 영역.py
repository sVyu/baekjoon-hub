import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)

def dfs(graph, check_graph, nx, ny, inc_xy, n):
    if check_graph[ny][nx] == 0:
        check_graph[ny][nx] = 2
        for i in range(4):
            new_x, new_y = nx + inc_xy[i][0], ny + inc_xy[i][1]
            if 0 <= new_x < n and 0 <= new_y < n:
                dfs(graph, check_graph, new_x, new_y, inc_xy, n)
        return True
    # else: return False

def solve():
    n = int(input())
    graph = [list(map(int, input().split())) for _ in range(n)]
    check_graph = [[0] * n for _ in range(n)]
    inc_xy = [[1,0], [0,1], [-1,0], [0,-1]]

    # 높이는 1이상 100 이하의 정수
    min_h, max_h = 100, 1
    for y in range(n):
        for x in range(n):
            if min_h > graph[y][x]: min_h = graph[y][x]
            if max_h < graph[y][x]: max_h = graph[y][x]
    # print(min_h, max_h)

    max_area = 1
    for h in range(min_h, max_h): # max_h는 계산 안 해도 됨
        # h 이하의 높이를 가지는 곳은 다 잠김
        for y in range(n):
            for x in range(n):
                if graph[y][x] <= h: check_graph[y][x] = 1
                else: check_graph[y][x] = 0

        count = 0
        # dfs 계산해서 count
        for y in range(n):
            for x in range(n):
                if dfs(graph, check_graph, x, y, inc_xy, n) == True:
                    count += 1
        if max_area < count : max_area = count
    print(max_area)

solve()