import sys
input = sys.stdin.readline

N, L = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]

ans = 0
# 가로
for x in range(N):
    possible_check = True
    stair_check = [False] * N

    for y in range(N-1):
        if not possible_check:
            break

        # 1칸 낮은 경우
        if board[x][y] == board[x][y+1]+1:
            # 경사로 놓을 칸까지 확보가 된 경우
            if y+L < N:
                for k in range(L):
                    if not stair_check[y+1+k]:
                        stair_check[y+1+k] = True
                    else:
                        possible_check = False
                        break
            # 칸 부족
            else:
                possible_check = False
                break
        
        # 1칸 높은 경우
        elif board[x][y] == board[x][y+1]-1:
            # 경사로 놓을 칸까지 확보가 된 경우
            if y+1-L >= 0:
                for k in range(L):
                    if not stair_check[y-k]:
                        stair_check[y-k] = True
                    else:
                        possible_check = False
                        break
            # 칸 부족
            else:
                possible_check = False
                break

        elif board[x][y] == board[x][y+1]:
            continue
        # 2층 이상 차이나는 경우
        else:
            possible_check = False
            break

    if possible_check:
        ans += 1

# 세로
for y in range(N):
    possible_check = True
    stair_check = [False] * N

    for x in range(N-1):
        if not possible_check:
            break

        # 1칸 낮은 경우
        if board[x][y] == board[x+1][y]+1:
            # 경사로 놓을 칸까지 확보가 된 경우
            if x+L < N:
                for k in range(L):
                    if not stair_check[x+1+k]:
                        stair_check[x+1+k] = True
                    else:
                        possible_check = False
                        break
            # 칸 부족
            else:
                possible_check = False
                break
        
        # 1칸 높은 경우
        elif board[x][y] == board[x+1][y]-1:
            # 경사로 놓을 칸까지 확보가 된 경우
            if x+1-L >= 0:
                for k in range(L):
                    if not stair_check[x-k]:
                        stair_check[x-k] = True
                    else:
                        possible_check = False
                        break
            # 칸 부족
            else:
                possible_check = False
                break

        elif board[x][y] == board[x+1][y]:
            continue
        # 2층 이상 차이나는 경우
        else:
            possible_check = False
            break

    if possible_check:
        ans += 1

print(ans)