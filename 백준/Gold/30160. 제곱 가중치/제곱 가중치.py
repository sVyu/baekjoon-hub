N = int(input())
ns = [0] + list(map(int, input().split()))

sums = [0]*(N+1)
for i in range(1, N+1):
    sums[i] = sums[i-1]+ns[i]
# print(sums)

ans, acc_tmp = 0, 0
for i in range(1, N+1):
    acc_tmp += 2*sums[i-1]+ns[i]
    ans += acc_tmp
    print(ans, end=' ')