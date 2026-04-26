N = int(input())
n1, n2 = 1, (N//2)+1
ans = []
for i in range(N):
    if i % 2:
        ans.append(n1)
        n1 += 1
    else:
        ans.append(n2)
        n2 += 1

print(*ans)