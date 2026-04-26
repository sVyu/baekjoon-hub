N, K = map(int, input().split())
ss = list(input())

eaten = [False]*N
ans = 0

for i in range(N):
    if ss[i] == 'P':
        for j in range(max(0, i-K), min(N, i+K+1)):
            if ss[j] == 'H' and not eaten[j]:
                eaten[j] = True
                ans += 1
                break

print(ans)