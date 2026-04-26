import sys
input = sys.stdin.readline
from collections import deque

def solve():
    N, M = map(int, input().split())
    board = [list(map(int, input().rstrip())) for _ in range(N)]
    cnt_board, area_board = [[0]*M for _ in range(N)], [[0]*M for _ in range(N)]
    visited = [[False]*M for _ in range(N)]
    # print(board)

    inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]
    zero_que, sec_zero_que = deque(), deque()
    area_num = 0

    # 0인 블럭들 처리
    for x in range(N):
        for y in range(M):
            if board[x][y] == 0 and not visited[x][y]:
                visited[x][y] = True
                zero_que.append([x, y])
                area_num += 1

            # 0인 곳을 기점으로 bfs 해서 몇 개 있는지 cnt
            cnt = 0
            while zero_que:
                cnt += 1
                sec_zero_que.append(zero_que[0])
                kx, ky = zero_que.popleft()

                for px, py in inc_xy:
                    nx, ny = kx+px, ky+py
                    if 0 <= nx < N and 0 <= ny < M and board[nx][ny] == 0 and not visited[nx][ny]:
                        visited[nx][ny] = True
                        zero_que.append([nx, ny])

            # 0으로 이어진 좌표마다 해당 영역의 total 개수를 저장
            cnt %= 10
            # print("szq", sec_zero_que)
            while sec_zero_que:
                kx, ky = sec_zero_que.popleft()
                cnt_board[kx][ky] = cnt
                area_board[kx][ky] = area_num

    # for x in range(N):
    #     print(area_board[x])

    # 상하좌우 합 계산
    for x in range(N):
        for y in range(M):
            if board[x][y] == 1:
                area_set = set()
                cnt = 1
                for px, py in inc_xy:
                    nx, ny = x+px, y+py
                    if 0 <= nx < N and 0 <= ny < M and board[nx][ny] == 0:
                        if area_board[nx][ny] not in area_set:
                            cnt += cnt_board[nx][ny]
                            area_set.add(area_board[nx][ny])
                print(cnt%10, end='')
            else:
                print(0, end='')
        print()

solve()