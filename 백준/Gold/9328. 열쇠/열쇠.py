import sys
input = sys.stdin.readline
from collections import deque

def open_doors(i, doors, q):
    while doors[i]:
        q.append(doors[i].popleft())

def check(visited, board, x, y, q, doors, keys):
    global ans

    if not visited[x][y] and board[x][y] != '*':
        # print(x,y)
        visited[x][y] = True
        ord_val = ord(board[x][y])

        # 빈 공간
        if board[x][y] == '.':
            q.append([x, y])
        # 문서
        elif board[x][y] == '$':
            ans += 1
            q.append([x, y])
        # A~Z : doors
        elif 65 <= ord_val <= 90:
            doors[ord_val-65].append([x, y])
            if keys[ord_val-65]:
                open_doors(ord_val-65, doors, q)
        # a~z : keys
        else:
            keys[ord_val-97] = True
            open_doors(ord_val-97, doors, q)
            q.append([x, y])

def solve():
    for _ in range(int(input())):
        global ans
        ans = 0

        h, w = map(int, input().split())
        board = [list(input().rstrip()) for _ in range(h)]
        # for x in range(h):
        #     print(board[x])
        visited = [[False]*w for _ in range(h)]
        inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]

        # 열쇠 check
        keys = [False]*26
        given_keys = list(input().rstrip())
        if given_keys[0] != '0':
            for key in given_keys:
                keys[ord(key)-97] = True
        # print(keys)
        doors = [deque() for _ in range(26)]

        q = deque()
        for k in range(w):
            for x, y in [[0, k], [h-1, k]]:
                check(visited, board, x, y, q, doors, keys)

        for k in range(h):
            for x, y in [[k, 0], [k, w-1]]:
                check(visited, board, x, y, q, doors, keys)
        # print(doors)
        # print(keys)

        while q:
            x, y = q.popleft()
            for px, py in inc_xy:
                nx, ny = x+px, y+py
                if 0 <= nx < h and 0 <= ny < w:
                    check(visited, board, nx, ny, q, doors, keys)

        print(ans)

solve()