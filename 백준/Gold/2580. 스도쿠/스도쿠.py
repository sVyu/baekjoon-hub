def btr(dot_idx, zero_dots_cnt, zero_dots, rows, columns, board, areas):
    x, y = zero_dots[dot_idx]
    for i in range(1, 10):
        if i not in rows[x] and i not in columns[y] and i not in areas[x//3][y//3]:
            dot_idx += 1
            board[x][y] = i
            rows[x].add(i)
            columns[y].add(i)
            areas[x//3][y//3].add(i)

            if dot_idx == zero_dots_cnt:
                for k in range(9):
                    print(*board[k])
                return True

            if btr(dot_idx, zero_dots_cnt, zero_dots, rows, columns, board, areas):
                return True

            dot_idx -= 1
            board[x][y] = 0
            rows[x].remove(i)
            columns[y].remove(i)
            areas[x//3][y//3].remove(i)

def solve():
    board = [list(map(int, input().split())) for _ in range(9)]
    # print(board)

    rows = [set(board[i][:]) for i in range(9)]
    columns = [set([board[i][j] for i in range(9)]) for j in range(9)]
    areas = [[set() for _ in range(3)] for _ in range(3)]
    for i in range(9):
        for j in range(9):
            areas[i//3][j//3].add(board[i][j])
    # print(areas)

    zero_dots = [[i, j] for i in range(9) for j in range(9) if board[i][j] == 0]
    zero_dots_cnt = len(zero_dots)
    # print(zero_dots_cnt)
    dot_idx = 0
    btr(dot_idx, zero_dots_cnt, zero_dots, rows, columns, board, areas)

solve()