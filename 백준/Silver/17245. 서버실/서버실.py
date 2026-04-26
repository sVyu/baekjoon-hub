import sys
input = sys.stdin.readline

N = int(input())
board = [list(map(int, input().split())) for _ in range(N)]
tot_com = sum(sum(board[x]) for x in range(N))
# print(tot_com)

bot, top = 0, int(1e7)
ans = 0
while bot <= top:
    mid = (bot+top)//2

    cool_com = 0
    for x in range(N):
        for y in range(N):
            cool_com += min(board[x][y], mid)

    if cool_com*2 >= tot_com:
        ans = mid
        top = mid-1
    else:
        bot = mid+1

print(ans)