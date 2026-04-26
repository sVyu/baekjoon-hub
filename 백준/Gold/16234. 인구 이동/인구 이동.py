import sys
input = sys.stdin.readline
from collections import deque

def check_need_popluation_move(N, L, R, board, inc_xy):
    for x in range(N):
        for y in range(N):
            for p_x, p_y in inc_xy:
                nx, ny = x + p_x, y + p_y
                if 0 <= nx < N and 0 <= ny < N :
                    if L <= abs(board[x][y] - board[nx][ny]) <= R:
                        return True
    return False

N, L, R = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

need_population_move = check_need_popluation_move(N, L, R, board, inc_xy)

ans = 0
while need_population_move:
    ans += 1
    
    que = deque()
    check = [[0]*N for _ in range(N)]

    # 시작점 찾기
    for x in range(N):
        for y in range(N):
            for p_x, p_y in inc_xy:
                nx, ny = x + p_x, y + p_y
                if 0 <= nx < N and 0 <= ny < N :
                    if L <= abs(board[x][y] - board[nx][ny]) <= R:
                        if check[x][y] == 0:
                            check[x][y] = 1
                            que.append([x, y])

    # 시작점을 기준으로 bfs 전개해서 인구이동 구현
    check = [[0]*N for _ in range(N)]
    # que : 기준점 xy que
    while que:
        x, y = que.popleft()
        if check[x][y] == 0:
            check[x][y] = 1
            population = board[x][y]
            area = 1
            
            # 방문한 xy를 저장하기 위한 set
            xy_set = set({tuple([x, y])})
            # print(xy_set)

            # pop_que -> 인구수, 칸 개수 구하기 위한 큐
            pop_que = deque([[x, y]])
            while pop_que:
                kx, ky = pop_que.popleft()
                # print("kx, ky", kx, ky)
                for p_x, p_y in inc_xy:
                    nx, ny = kx + p_x, ky + p_y
                    if 0 <= nx < N and 0 <= ny < N :
                        if L <= abs(board[kx][ky] - board[nx][ny]) <= R:
                            if check[nx][ny] == 0:
                                check[nx][ny] = 1

                                pop_que.append([nx, ny])
                                xy_set.add(tuple([nx, ny]))
                                population += board[nx][ny]
                                area += 1

            new_pop = population//area
            for sx, sy in xy_set:
                board[sx][sy] = new_pop

    # for x in range(N):
    #     print(board[x])
    # print()
    # input()
    need_population_move = check_need_popluation_move(N, L, R, board, inc_xy)

print(ans)