N = int(input())
l,r = 1, N
while l < r:
  print(l, end=' ')
  print(r, end=' ')
  l += 1
  r -= 1

if l == r:
  print(l)