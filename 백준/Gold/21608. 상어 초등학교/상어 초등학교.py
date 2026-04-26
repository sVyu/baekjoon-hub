import sys
input = sys.stdin.readline

def solve():
    N = int(input())
    S = [list(map(int, input().split())) for _ in range(N**2)]
    board = [[0]*N for _ in range(N)]
    inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]
    sit = set()
    favorite_num = dict()
    for idx in range(N**2):
        favorite_num[S[idx][0]] = S[idx][1:]
    # print(favorite_num)

    for idx in range(N**2):
        # 필요한 값들 plus
        sort_target = [[0, 0, 0, 0] for _ in range(N**2)]
        for x in range(N):
            for y in range(N):
                sort_target[N*x+y][2], sort_target[N*x+y][3] = x, y
                # cnt_favorite_num = 0
                # cnt_empty_space_near = 0

                for px, py in inc_xy:
                    nx, ny = x + px, y + py
                    if 0 <= nx < N and 0 <= ny < N:
                        if board[nx][ny] in S[idx][1:]:
                            # cnt_favorite_num += 1
                            sort_target[N*x+y][0] += 1
                        elif board[nx][ny] == 0:
                            # print(N, x, y)
                            # print(sort_target)
                            # cnt_empty_space_near += 1
                            sort_target[N*x+y][1] += 1

        # sort
        sort_target = sorted(sort_target, key=lambda x:(-x[0], -x[1], x[2], x[3]))
        # print(sort_target)
        # input()

        # 자리 배치
        for info in sort_target:
            x, y = info[2], info[3]
            if tuple([x, y]) not in sit:
                sit.add(tuple([x, y]))
                board[x][y] = S[idx][0]
                break

        # 확인용 코드
        # for x in range(N):
        #     print(board[x])
        # print()
    
    # 만족도 총합 계산
    satisfaction_degree = [0] + [10**i for i in range(4)]
    # print(satisfaction_degree)

    sum_of_satisfaction = 0
    for x in range(N):
        for y in range(N):
            s = 0
            for px, py in inc_xy:
                nx, ny = x+px, y+py
                if 0 <= nx < N and 0 <= ny < N:
                    if board[nx][ny] in favorite_num[board[x][y]]:
                        s += 1
            sum_of_satisfaction += satisfaction_degree[s]
    print(sum_of_satisfaction)

solve()