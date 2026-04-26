tired, n = map(int, input().split())
ts = sorted(list(map(int, input().split())))

ans = 0
for t in ts:
  if tired < 200:
    tired += t
    ans += 1

print(ans)