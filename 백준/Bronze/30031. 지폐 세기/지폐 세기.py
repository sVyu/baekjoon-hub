ans = 0
for _ in range(int(input())):
  x, y = map(int, input().split())
  cnt = y // 68
  x //= cnt
  
  if x == 136:
    ans += 1000*cnt
  elif x == 142:
    ans += 5000*cnt
  elif x == 148:
    ans += 10000*cnt
  else:
    ans += 50000*cnt

print(ans)