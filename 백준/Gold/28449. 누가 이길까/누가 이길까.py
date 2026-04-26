import sys
input = sys.stdin.readline

N, M = map(int, input().split())
ns = list(map(int, input().split()))
ms = list(map(int, input().split()))

limit = (int(1e5)+1)
cnt_ms = [0]*limit

for m in ms:
    cnt_ms[m] += 1

for i in range(1, limit):
    cnt_ms[i] += cnt_ms[i-1]

win, lose, draw = 0, 0, 0
for n in ns:
    win += cnt_ms[n-1]
    draw += cnt_ms[n]-cnt_ms[n-1]
    lose += M-cnt_ms[n]

print(win, lose, draw)