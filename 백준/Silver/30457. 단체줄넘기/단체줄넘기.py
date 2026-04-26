N = int(input())
ns = sorted(list(map(int, input().split())))
# print(ns)

check = [False]*N
ans = 0

pre = -1
for i in range(N):
    if pre < ns[i] and not check[i]:
        pre = ns[i]
        check[i] = True
        ans += 1

pre = -1
for i in range(N):
    if pre < ns[i] and not check[i]:
        pre = ns[i]
        check[i] = True
        ans += 1

print(ans)