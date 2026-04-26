N, K = map(int, input().split())
ns = list(map(int, input().split()))

sums = [0]*N
sums[0] = ns[0]
for i in range(1, N):
    sums[i] = sums[i-1]+ns[i]

print(sum(sorted(sums)[-K:]))