import sys
input = sys.stdin.readline
from collections import deque

def toggle(board, x, y):
    if board[x][y] == '*':
        board[x][y] = '.'
    else:
        board[x][y] = '*'

inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]
for _ in range(int(input())):
    target = tuple(tuple(input().rstrip()) for _ in range(3))
    # print(target)

    start_board = tuple([tuple(['.']*3) for _ in range(3)])
    # board_set = set(start_board)
    board_set = set()
    board_set.add(start_board)
    # print(board_set)

    q = deque([[start_board, 0]])
    while q:
        now, cnt = q.popleft()
        if now == target:
            print(cnt)
            break

        for x in range(3):
            for y in range(3):
                new_board = [list(now[i][:]) for i in range(3)]
                toggle(new_board, x, y)

                for px, py in inc_xy:
                    nx, ny = x+px, y+py
                    if 0 <= nx < 3 and 0 <= ny < 3:
                        toggle(new_board, nx, ny)

                tupled_new_board = tuple(tuple(new_board[i][:]) for i in range(3))
                if tupled_new_board not in board_set:
                    board_set.add(tupled_new_board)
                    q.append([tupled_new_board, cnt+1])