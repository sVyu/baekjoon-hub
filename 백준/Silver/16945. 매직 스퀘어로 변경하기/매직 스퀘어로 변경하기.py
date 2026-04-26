import itertools

board = [list(map(int, input().split())) for _ in range(3)]
board = [board[i][j] for i in range(3) for j in range(3)]

ans = 100
for k in itertools.permutations(range(1, 10), 9):
    # print(k)

    rs = [[k[3*i + j] for j in range(3)] for i in range(3)]
    # print(rs)

    cs = [[k[i + 3*j] for j in range(3)] for i in range(3)]
    # print(cs)

    std = (k[0]+k[4]+k[8])
    if std == (k[2]+k[4]+k[6]):
        pos = True

        for i in range(3):
            if std != sum(rs[i]) or std != sum(cs[i]):
                pos = False
                break

        if pos:
            tmp_sum = 0
            for i in range(9):
                tmp_sum += abs(k[i] - board[i])
            # print(tmp_sum)
            ans = min(ans, tmp_sum)

print(ans)