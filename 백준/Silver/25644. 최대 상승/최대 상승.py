N = int(input())
ns = list(map(int, input().split()))

ans = 0
min_val = ns[0]

for i in range(1, N):
    ans = max(ans, ns[i]-min_val)
    if min_val > ns[i]:
        min_val = ns[i]

print(ans)