n, m = map(int, input().split())
zs = [i for i in range(n+1)]

for _ in range(m):
  a, b = map(int, input().split())
  zs[a],zs[b] = zs[b],zs[a]

print(*zs[1:])