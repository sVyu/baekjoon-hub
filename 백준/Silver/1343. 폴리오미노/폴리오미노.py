board_list = list(input())
# print(board_list)

start_idx, polyomino_len = 0, 0
possible_check = True

for idx in range(len(board_list)):
    # print(idx)
    if board_list[idx] == 'X':
        if polyomino_len == 0: start_idx = idx
        polyomino_len += 1

        if polyomino_len == 4:
            board_list[start_idx : idx+1] = 'AAAA'
            polyomino_len = 0

    else: # case of '.'
        if polyomino_len == 2:
            board_list[start_idx : idx] = 'BB'
            polyomino_len = 0
        elif polyomino_len % 2 == 1:
            possible_check = False
            break
    # print(idx, board_list)

# case of list-end
# print(polyomino_len)
if polyomino_len == 2:
    board_list[start_idx:] = 'BB'
elif polyomino_len % 2 == 1:
    possible_check = False

if possible_check == True: print(*board_list, sep='')
else: print(-1)