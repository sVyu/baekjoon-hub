import sys
input = sys.stdin.readline

N = int(input())
mines_list = [list(input().rstrip()) for _ in range(N)]
map_list = [[0] * N for _ in range(N)]
# print(mines_list)

for x in range(N):
    for y in range(N):
        if mines_list[x][y] != '.':
            map_list[x][y] = '*'
            continue

        if x == 0: x_list = [0, 1]
        elif x == N-1: x_list = [-1, 0]
        else: x_list = [-1, 0, 1]

        if y == 0: y_list = [0, 1]
        elif y == N-1: y_list = [-1, 0]
        else: y_list = [-1, 0, 1]

        num_of_mines = 0
        for plus_x in x_list:
            nx = x + plus_x
            for plus_y in y_list:
                ny = y + plus_y
                if mines_list[nx][ny] != '.':
                    num_of_mines += int(mines_list[nx][ny])
        
        if num_of_mines >= 10: map_list[x][y] = 'M'
        else: map_list[x][y] = num_of_mines

for x in range(N):
    print(*map_list[x], sep='')