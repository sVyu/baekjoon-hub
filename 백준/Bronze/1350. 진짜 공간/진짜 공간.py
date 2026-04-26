n = int(input())
zs = list(map(int, input().split()))
base = int(input())

ans = 0
for z in zs:
  quo = z//base
  res = z%base
  ans += (quo + (1 if res else 0))*base
 
print(ans)