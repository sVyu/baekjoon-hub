import sys
input = sys.stdin.readline
from collections import defaultdict

r, c, k = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(3)]
board = [[0]*100 for _ in range(100)]

x_cnt, y_cnt = 3, 3
# x_limit, y_limit = [0]*100, [0]*100
longest_x_len = 3
longest_y_len = 3

for x in range(3):
    for y in range(3):
        board[x][y] = A[x][y]
    
    # x_limit[x] = 3
    # y_limit[x] = 3
# print(board[:3])

ans = 0
while (board[r-1][c-1] != k) and (ans <= 100):
    ans += 1
    # R 연산
    if x_cnt >= y_cnt:
        # print("R연산", x_cnt, y_cnt)
        for x in range(x_cnt):

            # 숫자별 개수 체크
            new_x_dict = defaultdict(int)
            for i in board[x][:y_cnt]:
                if i != 0:
                    new_x_dict[i] += 1
            
            # 조건에 맞게 정렬
            new_x = sorted(new_x_dict.items(), key=lambda x:(x[1],x[0]))
            # print(new_x)
            # input()

            # 값 할당
            this_len = 2 * len(new_x)
            for i in range(0, this_len, 2):
                board[x][i] = new_x[i//2][0]
                board[x][i+1] = new_x[i//2][1]
            # print(this_len)

            # x별 빈 자리 0으로 채워주고 limit 갱신
            # if this_len < x_limit[x]:
            if this_len < y_cnt:
                for i in range(this_len, y_cnt):
                    board[x][i] = 0
            # x_limit[x] = this_len
            
            # 가장 긴 x의 넘버 갱신
            # if x_limit[longest_x] <= this_len:
            #     longest_x = x
            if longest_x_len < this_len:
                longest_x_len = this_len

        # y_cnt = max(x_limit[:x_cnt])
        y_cnt = longest_x_len

    # C 연산
    else:
        # print("C연산", x_cnt, y_cnt)
        for y in range(y_cnt):

            # 숫자별 개수 체크
            new_y_dict = defaultdict(int)
            for i in [board[x][y] for x in range(x_cnt) if board[x][y] != 0]:
                if i != 0:
                    new_y_dict[i] += 1

            new_y = sorted(new_y_dict.items(), key=lambda x:(x[1],x[0]))
            # print(new_y)

            this_len = 2 * len(new_y)
            for i in range(0, this_len, 2):
                board[i][y] = new_y[i//2][0]
                board[i+1][y] = new_y[i//2][1]
            
            if this_len < x_cnt:
                for i in range(this_len, x_cnt):
                    board[i][y] = 0

            if longest_y_len < this_len:
                longest_y_len = this_len

        x_cnt = longest_y_len

    # for x in range(x_cnt):
    #     print(board[x][:y_cnt])
    # print()
    # input()

print(ans if ans <= 100 else -1)