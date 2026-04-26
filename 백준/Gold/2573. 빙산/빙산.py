import sys
from collections import deque
input = sys.stdin.readline

def solve():
    n, m = map(int, input().split())
    graph = [list(map(int, input().split())) for _ in range(n)]
    check_graph = [[0]*m for _ in range(n)]
    # print(graph)

    years = 0
    all_melt = False
    while not all_melt:
        years += 1
        inc_xy = [[1,0], [0,1], [-1,0], [0,-1]]

        # 1년이 지났을 때
        all_melt = True
        for ny in range(n):
            for nx in range(m):
                if graph[ny][nx] != 0:
                    for x, y in inc_xy:
                        if graph[ny][nx] > 0 and graph[ny + y][nx + x] == 0:
                            graph[ny][nx] -= 1
                            # 1개의 그래프로 bfs 방식에서 계산을 정확하게 하기 위해 0이 아닌 값으로 처리
                            if graph[ny][nx] == 0: graph[ny][nx] = -1
                            all_melt = False

        # 완전히 녹은 것들을 0으로 알맞게 초기화, check_graph 초기화
        for ny in range(n):
            for nx in range(m):
                if graph[ny][nx] == -1: graph[ny][nx] = 0
                check_graph[ny][nx] = 0

        # n 덩이 계산
        count = 0
        que = deque()
        for ny in range(n):
            for nx in range(m):
                if graph[ny][nx] != 0 and check_graph[ny][nx] == 0:
                    count += 1
                    if count > 1 : return years

                    check_graph[ny][nx] = 1
                    que.append([nx, ny])
                    while que:
                        # now_x, now_y = que.popleft()
                        now_x, now_y = que.pop()
                        for x, y in inc_xy:
                            if graph[now_y + y][now_x + x] != 0 and check_graph[now_y + y][now_x + x] == 0 :
                                check_graph[now_y + y][now_x + x] = 1
                                que.append([now_x + x, now_y + y])
        # print(count)
    return 0

print(solve())