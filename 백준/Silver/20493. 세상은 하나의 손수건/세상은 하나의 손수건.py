N, T = map(int, input().split())
inc_xy = [[1, 0], [0, -1], [-1, 0], [0, 1]]

x, y = 0, 0
now, d = 0, 0
for _ in range(N):
    n, s = input().split()
    n = int(n)

    px, py = inc_xy[d]
    x += px*(n-now)
    y += py*(n-now)

    turn = 1 if s == 'right' else -1
    d = (d+turn)%4
    now = n

px, py = inc_xy[d]
x += px*(T-now)
y += py*(T-now)

print(x, y)