import sys
from collections import deque

sys.setrecursionlimit(10**9)
input = sys.stdin.readline
que = deque()

def check_bfs(graph, check_graph, nx, ny, m, n):
    x = [1, 0, -1, 0]
    y = [0, 1, 0, -1]

    if(graph[nx][ny] == 1 and check_graph[nx][ny] == 0):
        check_graph[nx][ny] = 1
        
        for i in range(4):
            if 0 <= nx + x[i] < m and 0 <= ny + y[i] < n:
                check_bfs(graph, check_graph, nx+x[i], ny+y[i], m, n)
        return True

    else: return False


for _ in range(int(input())):
    m, n, k = map(int, input().split())

    # 입력값에 맞춰서 초기화
    graph = [[0] * n for _ in range(m)]
    check_graph = [[0] * n for _ in range(m)]

    for _ in range(k):
        dot_x, dot_y = map(int, input().split())
        graph[dot_x][dot_y] = 1
    
    total_area = 0
    for nx in range(m):
        for ny in range(n):
            if check_bfs(graph, check_graph, nx, ny, m, n):
                total_area += 1
    
    print(total_area)