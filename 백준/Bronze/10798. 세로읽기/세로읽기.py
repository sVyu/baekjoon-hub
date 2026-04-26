board = [list(input()) for _ in range(5)]
max_x = max([len(board[i]) for i in range(5)])
# print(max_x)

for x in range(5):
    for _ in range(max_x - len(board[x])):
        board[x].append('')

print(*[board[x][y] for y in range(max_x) for x in range(5)], sep='')