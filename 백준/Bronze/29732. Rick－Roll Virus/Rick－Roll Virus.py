N, M, K = map(int ,input().split())
s = list(input())

infected = [0]*N
for i in range(N):
    if s[i] == 'R':
        for k in range(max(0, i-K), min(N, i+K+1)):
            infected[k] = 1
# print(infected)

print("Yes" if sum(infected) <= M else "No")