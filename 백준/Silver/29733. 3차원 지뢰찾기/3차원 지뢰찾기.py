import sys
input = sys.stdin.readline

R, C, H = map(int, input().split())
board = [[list(input().rstrip()) for _ in range(R)] for _ in range(H)]
# print(board)

inc_xyz = [[x, y, z] for x in range(-1, 2) for y in range(-1, 2) for z in range(-1, 2) if not(not x and not y and not z)]
# print(len(inc_xyz))

cnt = [[[0]*C for _ in range(R)] for _ in range(H)]
for z in range(H):
    for x in range(R):
        for y in range(C):
            for px, py, pz in inc_xyz:
                nx, ny, nz = x+px, y+py, z+pz
                if 0 <= nx < R and 0 <= ny < C and 0 <= nz < H:
                    if board[nz][nx][ny] == '*':
                        cnt[z][x][y] += 1
# print(cnt)

for z in range(H):
    for x in range(R):
        for y in range(C):
            print('*' if board[z][x][y] =='*' else cnt[z][x][y]%10, end='')
        print()