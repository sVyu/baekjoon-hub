import sys
input = sys.stdin.readline
from collections import deque

def solve():
    N = int(input())
    inc_xy = [[1, 0], [0, 1], [-1, 0], [0, -1]]

    for _ in range(N):
        w, h = map(int, input().split())
        board = [list(input().rstrip()) for _ in range(h)]

        # 불 위치, 상근이가 서있을 수 있는 위치
        q_fires, q_sg = deque(), deque()
        for x in range(h):
            for y in range(w):
                if board[x][y] == '*':
                    q_fires.append([x, y])
                elif board[x][y] == '@':
                    q_sg.append([x, y])    

        pos = False
        time = 0
        while q_sg and (not pos):
            time += 1

            if q_fires:
                for _ in range(len(q_fires)):
                    x, y = q_fires.popleft()
                    for px, py in inc_xy:
                        nx, ny = x+px, y+py
                        if 0 <= nx < h and 0 <= ny < w and board[nx][ny] == '.':
                            board[nx][ny] = '*'
                            q_fires.append([nx, ny])

            if q_sg:
                for _ in range(len(q_sg)):
                    x, y = q_sg.popleft()
                    if (x in [0, h-1]) or (y in [0, w-1]):
                        pos = True
                        break

                    for px, py in inc_xy:
                        nx, ny = x+px, y+py
                        if 0 <= nx < h and 0 <= ny < w and board[nx][ny] == '.':
                            board[nx][ny] = '@'
                            q_sg.append([nx, ny])

                    if pos:
                        break

        print(time) if pos else print("IMPOSSIBLE")

solve()