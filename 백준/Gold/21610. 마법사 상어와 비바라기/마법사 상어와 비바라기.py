import sys
input = sys.stdin.readline

N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
cloud_move = [[], [0, -1], [-1, -1], [-1, 0], [-1, 1], [0, 1], [1, 1], [1, 0], [1, -1]]
inc_xy = [[1, 1], [1, -1], [-1, -1], [-1, 1]]

cloud = [[N-2, 0], [N-2, 1], [N-1, 0], [N-1, 1]]
for _ in range(M):
    di, si = map(int, input().split())
    rained = set()

    # 1, 2 check & 5 rained check
    px, py = cloud_move[di]
    for idx in range(len(cloud)):
        x, y = cloud[idx]
        nx, ny = (x+px*si)%N, (y+py*si)%N
        # print(x, y, nx, ny)

        board[nx][ny] += 1
        rained.add(tuple([nx, ny]))
        cloud[idx] = nx, ny
    #     print("::", nx, ny)
    # print()

    # 4
    for x, y in cloud:
        for px, py in inc_xy:
            nx, ny = x+px, y+py
            if 0 <= nx < N and 0 <= ny < N and board[nx][ny] > 0:
                board[x][y] += 1
    # for x in range(N):
    #     print(board[x])

    # 5
    cloud = [[x, y] for x in range(N) for y in range(N) if board[x][y] >= 2 and tuple([x, y]) not in rained]
    for x, y in cloud:
        board[x][y] -= 2
    
    # cloud = []
    # for x in range(N):
    #     for y in range(N):
    #         if board[x][y] >= 2 and tuple([x, y]) not in rained:
    #             board[x][y] -= 2
    #             cloud.append([x, y])
    # print(cloud\n)

ans = 0
for x in range(N):
    ans += sum(board[x])

print(ans)