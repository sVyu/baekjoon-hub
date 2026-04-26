import sys
input = sys.stdin.readline
from collections import defaultdict

N = int(input())
p = [list(map(int, input().split())) for _ in range(N)]

min_gap = 1e10
# N-3 까지 x 가능
for x in range(N-2):
    # 1부터 N-2까지 가능
    for y in range(1, N-1):
        # ex. 7-4-1 -1 = 1
        for d1 in range(1, min(N-x-1, y+1)):
            # 7-4-d1 -1
            for d2 in range(1, min(N-x-d1, N-y)):
                # print(x, y, d1, d2)
                board = [[0] * N for _ in range(N)]
                
                # board[x][y] = 5
                # board[x+d1][y-d1] = 5
                # board[x+d2][y+d2] = 5
                # board[x+d1+d2][y-d1+d2] = 5
                for i in range(d1+1):
                    board[x+i][y-i] = 5
                for i in range(d2+1):
                    board[x+i][y+i] = 5
                for i in range(d2+1):
                    board[x+d1+i][y-d1+i] = 5
                for i in range(d1+1):
                    board[x+d2+i][y+d2-i] = 5
                
                # 1
                for kx in range(x+d1):
                    for ky in range(y+1):
                        if board[kx][ky] != 5:
                            board[kx][ky] = 1
                        else:
                            break
                # 2
                for kx in range(x+d2+1):
                    for ky in range(N-1, y, -1):
                        if board[kx][ky] != 5:
                            board[kx][ky] = 2
                        else:
                            break
                
                # 3
                for kx in range(x+d1, N):
                    for ky in range(y-d1+d2):
                        if board[kx][ky] != 5:
                            board[kx][ky] = 3
                        else:
                            break
                
                # 4
                for kx in range(x+d2+1, N):
                    for ky in range(N-1, y-d1+d2-1, -1):
                        if board[kx][ky] != 5:
                            board[kx][ky] = 4
                        else:
                            break

                # for kx in range(N):
                #     print(board[kx])
                # print()
                # input()

                # 인구 차이 계산
                sum_p = defaultdict(int)
                for kx in range(N):
                    for ky in range(N):
                        if board[kx][ky] > 0:
                            sum_p[board[kx][ky]] += p[kx][ky]
                        else: # 0
                            sum_p[5] += p[kx][ky]

                sum_p = sorted(sum_p.items(), key=lambda x:(-x[1]))
                gap = sum_p[0][1]-sum_p[4][1]
                # print(gap)
                min_gap = min(min_gap, gap)
print(min_gap)