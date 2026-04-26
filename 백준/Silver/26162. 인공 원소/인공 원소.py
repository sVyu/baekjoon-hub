c = [False, False] + [True]*116
for i in range(118):
  if c[i]:
    for ii in range(2*i, 118, i):
      c[ii] = False

def check(n):
  for k in range(2, (n//2)+1):
    if c[k] and c[n-k]:
      print("Yes")
      return
  print("No")

N = int(input())
for _ in range(N):
  n = int(input())
  check(n)