s = input()
t = list("SciComLove")

ans = 0
for i in range(10):
  if(s[i] != t[i]):
    ans += 1

print(ans)