N = int(input())
board = [list(input()) for _ in range(N)]
ans = []

# row
cnt = 0
for x in range(N):
    cnt += len([1 for s in ''.join(board[x]).split('X') if len(s) >= 2])
ans.append(cnt)

# col
cnt = 0
for y in range(N):
    cnt += len([1 for s in ''.join([board[x][y] for x in range(N)]).split('X') if len(s) >= 2])
ans.append(cnt)

print(*ans)