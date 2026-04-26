import sys
input = sys.stdin.readline
from queue import deque

N = int(input())
g = [list(map(int, input().split())) for _ in range(N)]
fish_list = [0] * 7

nx, ny = 0, 0
for x in range(N):
    for y in range(N):
        if g[x][y] not in [0, 9]:
            fish_list[g[x][y]] += 1
        elif g[x][y] == 9:
            g[x][y] = 0
            nx, ny = x, y
# print(nx, ny)
# print(fish_list)

# up, left, right, down
inc_x = [-1, 0, 0, 1]
inc_y = [0, -1, 1, 0]

day = 0
body_size = 2
sum_for_size_up = 0
blocked_check = False

while sum(fish_list[:body_size]) != 0:
    xy_que, fish_xy_list = deque(), list()
    check_g = [[0]*N for _ in range(N)]
    check_g[nx][ny] = 1
    xy_que.append([nx, ny])

    fish_found_check = False
    blocked_day = 0
    while (not fish_found_check):
        # print(xy_que)
        if not xy_que:
            day -= blocked_day
            blocked_check = True
            break

        day += 1
        blocked_day += 1
        # print("day", day)
        for _ in range(len(xy_que)):
            tmp_x, tmp_y = xy_que.popleft()

            for idx in range(4):
                new_x = tmp_x + inc_x[idx]
                new_y = tmp_y + inc_y[idx]
                if 0 <= new_x < N and 0 <= new_y < N and check_g[new_x][new_y] == 0 and\
                    body_size >= g[new_x][new_y]:
                    # print(new_x, new_y)

                    check_g[new_x][new_y] = 1
                    xy_que.append([new_x, new_y])

                    if 0 < g[new_x][new_y] < body_size:
                        fish_xy_list.append([new_x, new_y])

        if len(fish_xy_list) != 0:
            new_x, new_y = sorted(fish_xy_list, key=lambda x:(x[0], x[1]))[0]
            fish_found_check = True
            fish_list[g[new_x][new_y]] -= 1
            g[new_x][new_y] = 0

            sum_for_size_up += 1
            if sum_for_size_up == body_size:
                body_size += 1
                sum_for_size_up = 0

            nx, ny = new_x, new_y
            # print("size!!", sum_for_size_up, body_size)

        # for x in range(N):
        #     print(g[x])
        # print()
    if blocked_check: break

print(day)