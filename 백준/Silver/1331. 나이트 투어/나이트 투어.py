import sys
input = sys.stdin.readline

chess_board_check = [[0] * 6 for _ in range(6)]
pre_xy_coordinate = list(input().rstrip())
pre_x, pre_y = ord(pre_xy_coordinate[0])-65, int(pre_xy_coordinate[1])-1
chess_board_check[pre_x][pre_y] = 1
start_x, start_y = pre_x, pre_y
success_check = True
# xy_coordinate = [list(input().rstrip()) for _ in range(35)]

for _ in range(35):
    xy_coordinate = list(input().rstrip())
    new_x, new_y = ord(xy_coordinate[0])-65, int(xy_coordinate[1])-1
    # print(xy_coordinate)
    
    if ((abs(pre_x - new_x) == 1 and abs(pre_y - new_y) == 2) or\
        (abs(pre_x - new_x) == 2 and abs(pre_y - new_y) == 1)) and\
        chess_board_check[new_x][new_y] == 0:
            chess_board_check[new_x][new_y] = 1
    else:
        success_check = False
        break

    pre_x, pre_y = new_x, new_y

if abs(start_x - pre_x) + abs(start_y - pre_y) != 3:
    success_check = False
# print(chess_board_check)

if success_check: print("Valid")
else: print("Invalid")