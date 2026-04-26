N = int(input())
size = 5**N
board = [[' ']*(size) for _ in range(size)]

def star(x, y, s):
    if s <= 1:
        board[x][y] = '*'
        return

    ns = s//5
    star(x, y+2*ns, ns)
    star(x+ns, y+2*ns, ns)

    for i in range(5):
        star(x+2*ns, y+i*ns, ns)
    for i in range(1, 4):
        star(x+3*ns, y+i*ns, ns)
    for i in [1, 3]:
        star(x+4*ns, y+i*ns, ns)

star(0, 0, size)

# ans
for x in range(size):
    print(*board[x], sep='')