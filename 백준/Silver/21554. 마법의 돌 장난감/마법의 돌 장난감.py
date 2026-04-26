N = int(input())
ns = list(map(int, input().split()))

ans, i = [], 0
while i < N-1:
    if ns[i] != i+1:
        for j in range(i+1, N):
            if ns[j] == i+1:
                ans.append([i+1, j+1])
                for k in range((j-i+1)//2):
                    ns[i+k], ns[j-k] = ns[j-k], ns[i+k]
    i += 1

print(len(ans))
for i in range(len(ans)):
    print(*ans[i])