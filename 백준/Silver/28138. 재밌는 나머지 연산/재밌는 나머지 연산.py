import math

N, R = map(int, input().split())

n = N-R
nset = set()

for i in range(1, math.isqrt(n)+1):
    if n % i == 0:
        nset.add(i)
        nset.add(n//i)
# print(nset)

print(sum(i for i in nset if i > R))