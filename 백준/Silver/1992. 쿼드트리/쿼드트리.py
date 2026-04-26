def divide_and_conquer(board, std_xy, dist):
    std_x, std_y = std_xy

    same = True
    std_num = board[std_x][std_y]
    for kx in range(std_x, std_x + dist):
        for ky in range(std_y, std_y + dist):
            if board[kx][ky] != std_num:
                same = False
                break

        if not same:
            break
    
    if same:
        print(std_num, end = '')
    
    else:
        print("(", end = '')
        half_dist = dist//2
        divide_and_conquer(board, [std_x, std_y], half_dist)
        divide_and_conquer(board, [std_x, std_y + half_dist], half_dist)
        divide_and_conquer(board, [std_x + half_dist, std_y], half_dist)
        divide_and_conquer(board, [std_x + half_dist, std_y + half_dist], half_dist)
        print(")", end = '')

def solve():
    N = int(input())
    board = [list(map(int, input())) for _ in range(N)]
    # for x in range(N):
    #     print(board[x])

    divide_and_conquer(board, [0, 0], N)

solve()