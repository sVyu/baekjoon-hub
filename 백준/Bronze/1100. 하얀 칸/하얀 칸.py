import sys
input = sys.stdin.readline

def solve():
    board = [list(input().rstrip()) for _ in range(8)]
    # print(board)

    ans = 0
    for x in range(8):
        for y in range(8):
            if (x+y) % 2 == 0 and board[x][y] == 'F':
                ans += 1
    print(ans)

solve()