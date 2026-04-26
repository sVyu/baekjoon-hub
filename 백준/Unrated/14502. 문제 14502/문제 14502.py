import sys
sys.setrecursionlimit(10**6)
input = sys.stdin.readline

def virus_bfs(virus_graph, nx, ny, n, m, plus_x, plus_y):
    for idx in range(4):
        new_x, new_y = nx + plus_x[idx], ny + plus_y[idx]
        if 0 <= new_x < n and 0 <= new_y < m and virus_graph[new_x][new_y] == 0:
            virus_graph[new_x][new_y] = 2
            virus_bfs(virus_graph, new_x, new_y, n, m, plus_x, plus_y)

def reset_graph(graph, blank_dot, wall_dot, virus_dot):
    new_list = [blank_dot, wall_dot, virus_dot]
    for i in range(3):
        for x, y in new_list[i]:
            graph[x][y] = i

def solve():
    n, m = map(int, input().split())
    graph = [list(map(int, input().split())) for _ in range(n)]
    # print(graph)

    # 0은 빈 칸, 1은 벽, 2가 바이러스
    # 빈 칸의 개수는 3개 이상
    blank_dots, wall_dots, virus_dots = [], [], []
    for i in range(n):
        for j in range(m):
            if graph[i][j] == 0 : blank_dots.append([i, j])
            elif graph[i][j] == 1: wall_dots.append([i, j])
            else: virus_dots.append([i, j])

    len_blank_dots = len(blank_dots)
    # print(len_blank_dot)
    max_count = 0

    for i in range(0, len_blank_dots-2):
        for j in range(i+1, len_blank_dots-1):
            for k in range(j+1, len_blank_dots):
                # graph 초기화
                reset_graph(graph, blank_dots, wall_dots, virus_dots)
                for x in [i, j, k]:
                    graph[blank_dots[x][0]][blank_dots[x][1]] = 1

                plus_x = [1, 0, -1, 0]
                plus_y = [0, 1, 0, -1]

                for nx, ny in virus_dots:
                    virus_bfs(graph, nx, ny, n, m, plus_x, plus_y)

                count = 0
                for nx in range(n):
                    for ny in range(m):
                        if graph[nx][ny] == 0: count += 1
                if max_count < count: max_count = count
    return max_count

print(solve())