import sys
input = sys.stdin.readline

for _ in range(int(input())):
    N = int(input())
    ns = [0] + list(map(int, input().split()))
    M = int(input())
    board = [[1]+[0]*M for _ in range(N+1)]

    for x in range(1, N+1):
        for y in range(1, M+1):
            board[x][y] = board[x-1][y]
            c = ns[x]
            if y >= c:
                board[x][y] += board[x][y-c]

    print(board[N][M])