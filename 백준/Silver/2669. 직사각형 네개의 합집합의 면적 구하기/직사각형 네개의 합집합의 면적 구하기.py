board = [[0]*102 for _ in range(102)]
for _ in range(4):
    x1, y1, x2, y2 = map(int, input().split())
    for x in range(x1, x2):
        board[x][y1] += 1
        board[x][y2] -= 1

ans = 0
for x in range(1, 101):
    k = 0
    for y in range(1, 101):
        k += board[x][y]
        if k > 0:
            ans += 1

# for x in range(10, -1, -1):
#     print(board[x][:10])

print(ans)