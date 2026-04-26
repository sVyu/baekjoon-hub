def solve():
    board = [[0]*101 for _ in range(101)]
    for _ in range(int(input())):
        x, y = map(int, input().split())
        for nx in range(x, x+10):
            for ny in range(y, y+10):
                board[nx][ny] += 1

    ans = 0
    for x in range(1, 101):
        for y in range(1, 101):
            if board[x][y] != 0:
                ans += 1

    print(ans)

solve()