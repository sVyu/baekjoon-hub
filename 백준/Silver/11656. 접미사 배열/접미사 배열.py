ss = input()
n = len(ss)

ans = ['' for _ in range(n)]
for i in range(n):
  ans[i] = ss[i:]

for a in sorted(ans):
  print(a)