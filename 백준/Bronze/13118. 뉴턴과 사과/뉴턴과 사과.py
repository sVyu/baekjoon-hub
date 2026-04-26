p = list(map(int, input().split()))
x, y, r = map(int, input().split())

ans = 0
for idx in range(len(p)):
    if p[idx] == x:
        ans = idx+1
        break

print(ans)