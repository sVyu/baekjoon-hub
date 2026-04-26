N = int(input())
ns = list(map(int, input().split()))
new_ns = [max(0, sum(ns[i:min(N, i+3)])) for i in range(N)]
# print(new_ns)

dp = [0]*N
dp[:3] = new_ns[:3]

for i in range(3, N):
    dp[i] = max(dp[max(0, i-5):i-2])+new_ns[i]

print(sum(ns)+max(dp[-3:]))