N, X = map(int, input().split())
ns = list(map(int, input().split()))

l, r = 0, X-1
now = sum(ns[l:r+1])
max_sum = now
cnt = 1

while True:
    r += 1
    if r >= N:
        break
    now += ns[r]
    now -= ns[l]
    l += 1

    if max_sum < now:
        max_sum = now
        cnt = 1
    elif max_sum == now:
        cnt += 1

print(max_sum, cnt, sep='\n') if max_sum > 0 else print('SAD')