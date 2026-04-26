import sys
input = sys.stdin.readline
import math

N = int(input())
board = [list(map(int, input().split())) for _ in range(N)]
prof_xy = list()
target_xy = list()

for x in range(N):
    for y in range(N):
        if board[x][y] == 2:
            prof_xy = [x, y]
        elif board[x][y] == 5:
            target_xy = [x, y]
# print(prof_xy, target_xy)

ans = 0
if math.sqrt((prof_xy[0]-target_xy[0])**2 + (prof_xy[1]-target_xy[1])**2) >= 5:
    students = 0
    for x in range(min(prof_xy[0], target_xy[0]), max(prof_xy[0], target_xy[0])+1):
        for y in range(min(prof_xy[1], target_xy[1]), max(prof_xy[1], target_xy[1])+1):
            if board[x][y] == 1:
                students += 1

    if students >= 3:
        ans = 1

print(ans)