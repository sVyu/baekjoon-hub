import sys
input = sys.stdin.readline

N = int(input())
xs = list(map(int, input().split()))

pos = True
if N > 1:
    rs = list(map(int, input().split()))
    mx = rs[0]

    for i in range(N-1):
        if mx < xs[i]:
            break
        nx = xs[i]+rs[i]
        if mx < nx:
            mx = nx

    if mx < xs[N-1]:
        pos = False

print('권병장님, 중대장님이 찾으십니다' if pos else '엄마 나 전역 늦어질 것 같아')