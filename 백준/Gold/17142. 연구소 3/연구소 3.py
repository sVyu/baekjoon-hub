import sys
input = sys.stdin.readline
import itertools
from collections import deque

def pos_check(N, board):
    for x in range(N):
        for y in range(N):
            if board[x][y] == 0:
                return False
    return True

def solve():
    N, M = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(N)]
    inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

    virus = []
    for x in range(N):
        for y in range(N):
            if board[x][y] == 2:
                virus.append([x, y])
    # print(virus)
    len_virus = len(virus)

    total_min_time = -10000
    for idxs in itertools.combinations(range(0,len_virus), M):
        # print(idxs)
        virus_on = set(tuple([tuple(virus[idx]) for idx in idxs]))
        # print(virus_on)
        # input()

        # 빈 칸에 마이너스 값으로 최소 시간 계산
        que = deque()
        for v in virus_on:
            que.append(v)

        # tmp_board로 진행
        tmp_board = [[] for _ in range(N)]
        for x in range(N):
            tmp_board[x] = board[x][:]

        k = 0
        while que:
            k -= 1
            for _ in range(len(que)):
                x, y = que.popleft()
                for p_x, p_y in inc_xy:
                    nx, ny = x + p_x, y + p_y

                    if 0 <= nx < N and 0 <= ny < N:
                        if tmp_board[nx][ny] == 0:
                            tmp_board[nx][ny] = k
                            que.append([nx, ny])

                        elif tmp_board[nx][ny] == 2:
                            if tuple([nx, ny]) not in virus_on:
                                virus_on.add(tuple([nx, ny]))
                                que.append([nx, ny])
            
        # for x in range(N):
        #     print(tmp_board[x])
        # input()

        # 바이러스를 퍼뜨릴 수 없는 경우
        if not pos_check(N, tmp_board):
            # print("not_pos")
            continue

        # 다 퍼질 수 있으면
        else:
            # 해당 조합에서의 최소값
            this_min_time = 0
            for x in range(N):
                for y in range(N):
                    if this_min_time > tmp_board[x][y]:
                        this_min_time = tmp_board[x][y]

            total_min_time = max(total_min_time, this_min_time)
        # print("total_min_time", total_min_time)
        # input()

    print(-total_min_time if total_min_time != -10000 else -1)

solve()