import math

A, B = map(int, input().split())
limit = math.isqrt(B)
checks = [False, False] + [True]*(limit-1)

for i in range(2, limit+1):
    if checks[i]:
        for ii in range(2*i, limit+1, i):
            checks[ii] = False
primes = [i for i in range(2, limit+1) if checks[i]]
# print(len(primes))

ans = 0
for p in primes:
    now_val = p**2
    while now_val <= B:
        if now_val >= A:
            ans += 1
        now_val *= p
        # print(ans, now_val)

print(ans)