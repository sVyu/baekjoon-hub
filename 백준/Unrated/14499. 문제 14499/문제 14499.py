N, M, x, y, K = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
cmd = list(map(int, input().split()))
direction = [[], [0, 1], [0, -1], [-1, 0], [1, 0]]
top, bot, left, right, up, down = [0]*6

for i in range(K):
    nx, ny = x + direction[cmd[i]][0], y + direction[cmd[i]][1]
    # print("cmd(i)", i, cmd[i])
    # print(nx, ny)
    if 0 <= nx < N and 0 <= ny < M:
        tmp_bot = bot
        if cmd[i] == 1:
            bot = right
            right = top
            top = left
            left = tmp_bot
        elif cmd[i] == 2:
            bot = left
            left = top
            top = right
            right = tmp_bot
        elif cmd[i] == 3:
            bot = up
            up = top
            top = down
            down = tmp_bot
        else:
            bot = down
            down = top
            top = up
            up = tmp_bot

        if board[nx][ny] == 0:
            board[nx][ny] = bot
        else:
            bot = board[nx][ny]
            board[nx][ny] = 0
        print(top)
        x, y = nx, ny