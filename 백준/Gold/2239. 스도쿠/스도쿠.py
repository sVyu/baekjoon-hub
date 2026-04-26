def btr(board, std_x, std_y, num_set_3x3, num_set_x, num_set_y):
    for x in range(std_x, 9):
        for y in range(0 if std_x != x else std_y, 9):
            if board[x][y] == 0:
                for i in range(1, 10):
                    # 같은 3x3 구간 검사 및 같은 행, 열 검사
                    if i not in num_set_3x3[x//3][y//3]:
                        if (i not in num_set_x[x]) and (i not in num_set_y[y]):
                            board[x][y] = i
                            num_set_3x3[x//3][y//3].add(i)
                            num_set_x[x].add(i)
                            num_set_y[y].add(i)

                            # 스도쿠 완성 (끝 부분이 원래 0인 경우)
                            if x == 8 and y == 8:
                                return board

                            return_val = btr(board, x, y+1, num_set_3x3, num_set_x, num_set_y)
                            if return_val != None:
                                return return_val

                            # 컴파일러가 이 주석 부분을 지나간다는 건 스도쿠 완성이 안 되는 경우라는 뜻
                            # 추가했던 값 다시 취소
                            board[x][y] = 0
                            num_set_3x3[x//3][y//3].remove(i)
                            num_set_x[x].remove(i)
                            num_set_y[y].remove(i)

                return # 이 부분 중요, 한 번에 한 좌표만 해야함

            # 스도쿠 완성 (끝 부분이 원래 0이 아닌 경우)
            if x == 8 and y == 8:
                # for kx in range(9):
                #     print(board[kx])
                return board

def solve():
    board = [list(map(int, str(input()))) for _ in range(9)]
    # for x in range(9):
    #     print(board[x])

    num_set_3x3 = [[set() for _ in range(3)] for _ in range(3)]
    num_set_x = [set() for _ in range(9)]
    num_set_y = [set() for _ in range(9)]

    for x in range(9):
        for y in range(9):
            if board[x][y] != 0:
                num_set_3x3[x//3][y//3].add(board[x][y])
                num_set_x[x].add(board[x][y])
                num_set_y[y].add(board[x][y])
    # print(num_set_3x3)
    # print(num_set_x)
    # print(num_set_y)

    board = btr(board, 0, 0, num_set_3x3, num_set_x, num_set_y)
    for x in range(9):
        print(*board[x], sep='')

solve()