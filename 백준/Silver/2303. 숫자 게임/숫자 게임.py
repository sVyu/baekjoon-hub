N = int(input())

ans = [-1, -1]
for i in range(N):
  ns = list(map(int, input().split()))
  tmp = 0
  for a in range(3):
    for b in range(a+1, 4):
      for c in range(b+1, 5):
        tmp = max(tmp, (ns[a]+ns[b]+ns[c]) % 10)

  if ans[0] <= tmp:
    ans = [tmp, i+1]

print(ans[1])