import sys
input = sys.stdin.readline

N, _ = map(int, input().split())
biggest_frets = [[0] for _ in range(N+1)]
ans = 0
for _ in range(N):
    line, pret = map(int, input().split())

    while biggest_frets[line][-1] > pret:
        biggest_frets[line].pop()
        ans += 1

    if biggest_frets[line][-1] != pret:
        biggest_frets[line].append(pret)
        ans += 1

print(ans)