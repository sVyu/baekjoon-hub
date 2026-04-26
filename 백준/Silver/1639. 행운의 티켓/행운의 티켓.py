ns = [0] + list(map(int, input()))
N = len(ns)
sums = [ns[0]]*N
for i in range(1, N):
    sums[i] = sums[i-1] + ns[i]
# print(sums)

ans = 0
for i in range(0, N-1):
    k = 1
    while i+2*k < N:
        if (sums[i+k]-sums[i]) == (sums[i+2*k]-sums[i+k]):
            ans = max(ans, 2*k)
        k += 1
print(ans)