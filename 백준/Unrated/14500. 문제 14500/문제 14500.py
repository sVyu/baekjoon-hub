import sys
input = sys.stdin.readline

N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]

max_val = 0
# 1자 가로, 세로
for x in range(N):
    for y in range(M-3):
        sum_val = sum(board[x][y:y+4])
        # sum_val = 0
        # for k in range(4):
        #     sum_val += board[x][y+k] 

        if max_val < sum_val:
            max_val = sum_val
            # print("[1]", max_val, x, y)
            # input()

for y in range(M):
    for x in range(N-3):
        sum_val = 0
        for k in range(4):
            sum_val += board[x+k][y] 
        if max_val < sum_val:
            max_val = sum_val
            # print("[2]", max_val, x, y)
            # input()            

# 네모
for x in range(N-1):
    for y in range(M-1):
        sum_val = 0
        sum_val += board[x][y] + board[x][y+1] + board[x+1][y] + board[x+1][y+1]
        if max_val < sum_val:
            max_val = sum_val
            # print("[3]", max_val, x, y)
            # input()

# 6칸 2x3
# L, Z, 'ㅗ' block
block = [[1,1,1,1,0,0], [1,1,1,0,0,1], [1,0,0,1,1,1], [0,0,1,1,1,1],
        [0,1,1,1,1,0], [1,1,0,0,1,1],
        [0,1,0,1,1,1], [1,1,1,0,1,0]
]

for x in range(N-1):
    for y in range(M-2):
        for k in range(8):
            sum_val = 0
            block_idx = 0
            for kx in range(2):
                for ky in range(3):
                    sum_val += board[x + kx][y + ky] * block[k][block_idx]
                    block_idx += 1
            # print(x, y, k, sum_val)

            if max_val < sum_val:
                max_val = sum_val
                # print("[4]", max_val, x, y)
                # input()

# 6칸 3x2
block = [[1,0,1,0,1,1], [1,1,1,0,1,0], [1,1,0,1,0,1], [0,1,0,1,1,1],
        [1,0,1,1,0,1], [0,1,1,1,1,0],
        [1,0,1,1,1,0], [0,1,1,1,0,1]
]

for x in range(N-2):
    for y in range(M-1):
        for k in range(8):
            sum_val = 0
            block_idx = 0
            for kx in range(3):
                for ky in range(2):
                    sum_val += board[x + kx][y + ky] * block[k][block_idx]
                    block_idx += 1

            if max_val < sum_val:
                max_val = sum_val
                # print("[5]", max_val, x, y)
                # input()
print(max_val)