def reverse_d(d):
    if d == 1:
        return 2
    elif d == 2:
        return 1
    elif d == 3:
        return 4
    else:
        return 3

import sys
input = sys.stdin.readline
from collections import deque

N, K = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
order = [[deque() for _ in range(N)] for _ in range(N)]

horse = [0]*(K)
for i in range(K):
    x, y, d = map(int, input().split())
    horse[i] = [x-1, y-1, d]
    order[x-1][y-1].append(i)

# for x in range(N):
#     for y in range(N):
#         print(x, y, order[x][y])

inc_d = [[], [0, 1], [0, -1], [-1, 0], [1, 0]]
len_horse = len(horse)

turn = 0
finish = False

while (not finish) and (turn <= 1000):
    turn += 1

    # 말 이동
    # for idx in range(len_horse):
    idx = 0
    while idx < len_horse:
        # print("idx", idx)
        x, y, d = horse[idx]

        # 이동하려는 칸
        nx, ny = x + inc_d[d][0], y + inc_d[d][1]

        # 맵 밖으로 벗어나거나 해당 칸이 파랑인 경우
        if not(0 <= nx < N and 0 <= ny < N) or board[nx][ny] == 2:
            # 방향 바꾸고
            # horse[idx][2] = reverse_d(horse[idx][2])
            d = reverse_d(d)
            horse[idx][2] = d

            # 다시 다음 칸 확인
            nx, ny = x + inc_d[d][0], y + inc_d[d][1]

            # 이번에도 범위 나가거나 파랑칸이면 idx 1 올려서 다음 말 진행
            if not (0 <= nx < N and 0 <= ny < N) or board[nx][ny] == 2:
                idx += 1
            continue

        # 범위 정상
        else:
            # 흰색
            if board[nx][ny] == 0:
                tmp_o = deque()
                while order[x][y]:
                    o = order[x][y].pop()
                    tmp_o.append(o)
                    horse[o][0] = nx
                    horse[o][1] = ny
                    if o == idx:
                        break
                
                while tmp_o:
                    order[nx][ny].append(tmp_o.pop())

            # 빨강
            elif board[nx][ny] == 1:
                tmp_o = deque()
                while order[x][y]:
                    o = order[x][y].pop()
                    tmp_o.append(o)
                    horse[o][0] = nx
                    horse[o][1] = ny
                    if o == idx:
                        break

                while tmp_o:
                    order[nx][ny].append(tmp_o.popleft())
        
        # 종료 조건 확인
        if 0 <= nx < N and 0 <= ny < N and len(order[nx][ny]) >= 4:
            finish = True
            break

        # 디버깅용 코드
        # print("turn", turn, idx)
        # for kx in range(N):
        #     for ky in range(N):
        #         print(order[kx][ky], end = ' ')
        #     print()
        # print()
        
        idx += 1
    # input()

print(turn if turn <= 1000 else -1)