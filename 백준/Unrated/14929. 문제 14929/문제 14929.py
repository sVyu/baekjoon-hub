N = int(input())
ns = list(map(int, input().split()))

ans = sum(ns)**2
for n in ns:
  ans -= n**2

print(ans//2)