from collections import deque
# 이동 구현 함수 [말 4개의 위치, 점수]
def yut_move(board, h_xy:list, left_move):
    x, y = h_xy

    # 이전에 파란색 칸에 도착한 경우를 체크하기 위한 if문
    if x == 0 and y == len(board[x])-1:
        x, y = 4, 0
        left_move -= 1
    elif x == 1 and y == len(board[x])-1:
        x, y = 5, 0
        left_move -= 1
    elif x == 2 and y == len(board[x])-1:
        x, y = 6, 0
        left_move -= 1

    # 이동
    while left_move > 0:
        # print(x, y, left_move)
        move = min(len(board[x])-1-y, left_move)
        y += move
        left_move -= move

        # 빨간 길
        if x == 0 and y == len(board[x])-1:
            if left_move > 0:
                x, y = 1, 0
                left_move -= 1
        elif x == 1 and y == len(board[x])-1:
            if left_move > 0:
                x, y = 2, 0
                left_move -= 1
        elif x == 2 and y == len(board[x])-1:
            if left_move > 0:
                x, y = 3, 0
                left_move -= 1
        elif x == 3 and y == len(board[x])-1:
            if left_move > 0:
                x, y = 7, 3
                left_move -= 1

        # 파란 길
        elif x == 4 and y == len(board[x])-1:
            if left_move > 0:
                x, y = 7, 0
                left_move -= 1
        elif x == 5 and y == len(board[x])-1:
            if left_move > 0:
                x, y = 7, 0
                left_move -= 1
        elif x == 6 and y == len(board[x])-1:
            if left_move > 0:
                x, y = 7, 0
                left_move -= 1
        elif x == 7 and y == len(board[x])-1:
            left_move = 0

    return [x, y]

yut = list(map(int, input().split()))
board = [[0, 2, 4, 6, 8, 10],
         [12, 14, 16, 18, 20],
         [22, 24, 26, 28, 30],
         [32, 34, 36, 38],
         # 파란색 길
         [13, 16, 19],
         [22, 24],
         [28, 27, 26],
         # 파란색 이후 공통적으로 겹치는 길
         [25, 30, 35, 40, 0]]

que = deque()
que.append([[0, yut[0]], [0, 0], [0, 0], [0, 0], board[0][yut[0]], 1])

max_score = 0
while que:
    h0, h1, h2, h3, score, cnt = que.popleft()
    h = [h0, h1, h2, h3]

    # 이동
    for idx in range(4):
        # 이미 도착한 말이면 continue
        if h[idx] == [7, 4]:
            continue
        # 다음 칸 계산해서 만약 해당 칸이 도착이 아니면서 말이 있으면 continue
        next_xy = yut_move(board, h[idx], yut[cnt])
        if next_xy != [7, 4] and next_xy in h:
                continue

        # new_h = [h[i] for i in range(4) if i != idx else next_xy]
        new_h = [0]*4
        for i in range(4):
            if i != idx:
                new_h[i] = h[i]
            else:
                new_h[i] = next_xy
        # input()

        # 이동 후 점수 계산 이후
        # score += board[next_xy[0]][next_xy[1]]
        tmp_score = score + board[next_xy[0]][next_xy[1]]
        if next_xy != [7, 4]:
            if max_score < tmp_score:
                max_score = tmp_score

        # print(h)
        # print(new_h)
        # print(cnt)
        # print(score, tmp_score, max_score)
        # input()

        if cnt < 9:
            que.append([new_h[0], new_h[1], new_h[2], new_h[3], tmp_score, cnt+1])

print(max_score)