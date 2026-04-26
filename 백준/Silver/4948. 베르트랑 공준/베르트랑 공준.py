limit = 2*123456
s = [False, False] + [True]*(limit-1)
for i in range(2, limit+1):
    if s[i]:
        for ii in range(2*i, limit+1, i):
            s[ii] = False

cnt = [0]*(limit+1)
for i in range(2, limit+1):
    cnt[i] = cnt[i-1]
    if s[i]:
        cnt[i] += 1

n = int(input())
while n > 0:
    print(cnt[2*n]-cnt[n])
    n = int(input())