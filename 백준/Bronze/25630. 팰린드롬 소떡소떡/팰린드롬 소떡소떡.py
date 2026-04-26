N = int(input())
s = list(input())

ans = 0
l, r = 0, N-1
while l < r:
  if s[l] != s[r]:
    ans += 1
  l += 1
  r -= 1

print(ans)