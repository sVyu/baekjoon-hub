N, M = map(int, input().split())
cnt_n, cnt_m = 0, 0
now_n, now_m = -1, -1
ns = sorted(list(map(int, input().split())))
ms = sorted(list(map(int, input().split())))

for n in ns:
    if now_n <= n:
        now_n = n+100
        cnt_n += 1

for m in ms:
    if now_m <= m:
        now_m = m+360
        cnt_m += 1

print(cnt_n, cnt_m)