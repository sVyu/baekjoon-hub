s = list(input())
ans = []

N = len(s)
for i in range(N-2):
  for j in range(i+1, N-1):
    for k in range(j+1, N):
      ans.append(s[:j][::-1]+s[j:k][::-1]+s[k:][::-1])

print(''.join(sorted(ans)[0]))