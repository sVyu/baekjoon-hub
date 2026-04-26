N = int(input())
ns = list(map(int, input().split()))
ans = [0]*N
stack = []

for idx in range(N-1, -1, -1):
    while stack and ns[stack[-1]] <= ns[idx]:
        ans[stack.pop()] = idx+1
    stack.append(idx)

print(*ans)