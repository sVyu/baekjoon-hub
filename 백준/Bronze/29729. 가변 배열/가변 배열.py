szero, N, M = map(int, input().split())
U = 0

for _ in range(N+M):
    cmd = int(input())
    if cmd:
        U += 1
        if szero < U:
            szero *= 2
    else:
        U -= 1

print(szero)