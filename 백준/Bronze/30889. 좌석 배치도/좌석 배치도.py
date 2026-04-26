N = int(input())
board = [['.']*20 for _ in range(10)]

for _ in range(N):
    sit = input()
    a, n = ord(sit[0])-65, int(sit[1:])
    board[a][n-1] = 'o'

for x in range(10):
    print(*board[x], sep='')