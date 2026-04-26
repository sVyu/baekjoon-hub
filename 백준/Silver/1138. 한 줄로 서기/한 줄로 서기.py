N = int(input())
nums = list(map(int, input().split()))

ans = [0] * N
idxs = [i for i in range(N)]

for i in range(N):
    ans[idxs[nums[i]]] = i+1
    del idxs[nums[i]]

print(*ans)