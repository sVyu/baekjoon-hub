N, k = map(int, input().split())

now = 0
w = 1
base = 9

while (N > 0) & (w <= k):
    # mv : min_val
    mv = min(N, k//w, base)
    N -= mv
    k -= mv*w
    now += mv

    w += 1
    base *= 10
# print(now, N, k)

if k == 0:
    print(now % 10)
elif k > 0:
    if N > 0:
        now += 1
        k -= 1
        list_now = list(str(now))
        print(list_now[k])
    else:
        print(-1)