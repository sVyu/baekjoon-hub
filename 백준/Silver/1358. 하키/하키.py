W, H, X, Y, P = map(int, input().split())
R = H/2

ans = 0
for _ in range(P):
    px, py = map(int, input().split())

    if px < X:
        if ((px-X)**2 + (py-Y-R)**2) <= R**2:
            ans += 1
    elif X <= px < X+W:
        if Y <= py <= Y+2*R:
            ans += 1
    else:
        if ((px-X-W)**2 + (py-Y-R)**2) <= R**2:
            ans += 1

print(ans)