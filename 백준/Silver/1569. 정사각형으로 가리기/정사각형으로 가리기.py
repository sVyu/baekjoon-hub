def solve():
    N = int(input())
    pts = [list(map(int, input().split())) for _ in range(N)]

    gaps = set()
    for i in range(N-1):
        for j in range(i+1, N):
            gaps.add(abs(pts[i][0]-pts[j][0]))
            gaps.add(abs(pts[i][1]-pts[j][1]))
    # gaps = sorted(gaps)
    # print(gaps)

    for i in range(N):
        for j in range(N):
            for d in gaps:
                x, y = pts[i][0], pts[j][1]
                for px, py in [[d, d], [d, -d], [-d, -d], [-d, d]]:
                    nx, ny = x+px, y+py
                    # print(x, y, nx, ny, d)
                    xs, ys = sorted([x, nx]), sorted([y, ny])

                    can_make_square = True
                    for ptx, pty in pts:
                        if (ptx not in xs) and (pty not in ys):
                            can_make_square = False
                            break
                        if (ptx in xs and not (ys[0] <= pty <= ys[1])) or (pty in ys and not (xs[0] <= ptx <= xs[1])):
                            can_make_square = False
                            break
                    if can_make_square:
                        print(d)
                        return
    print(-1)

solve()