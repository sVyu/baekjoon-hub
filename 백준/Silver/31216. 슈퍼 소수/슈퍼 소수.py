import sys
input = sys.stdin.readline

checks = [True]*1000001
for i in range(2, 1000001):
    if checks[i]:
        for ii in range(2*i, 1000001, i):
            checks[ii] = False
primes = [i for i in range(2, 1000001) if checks[i]]

ans = [0]
for p in primes:
    if p <= 30001:
        ans.append(primes[p-1])

for _ in range(int(input())):
    print(ans[int(input())])