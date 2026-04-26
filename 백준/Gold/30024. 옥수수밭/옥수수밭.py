from heapq import heappush, heappop
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
inc_xy = [[0, 1], [1, 0], [0, -1], [-1, 0]]
check = [[False]*M for _ in range(N)]

xy_set = set()
for x in [0, N-1]:
    for y in range(M):
        check[x][y] = True
        xy_set.add(tuple([x, y]))

for x in range(N):
    for y in [0, M-1]:
        check[x][y] = True
        xy_set.add(tuple([x, y]))
# print(len(xy_set))

heap = []
for x, y in xy_set:
    heappush(heap, [-board[x][y], x, y])
# print(heap)

for _ in range(int(input())):
    val, x, y = heappop(heap)
    print(x+1, y+1)

    for px, py in inc_xy:
        nx, ny = x+px, y+py
        if 0 <= nx < N and 0 <= ny < M and not check[nx][ny]:
            check[nx][ny] = True
            heappush(heap, [-board[nx][ny], nx, ny])