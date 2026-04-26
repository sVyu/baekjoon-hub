N, M = map(int, input().split())

if N >= M:
  print(0)
else:
  val = 1
  for n in range(2, N+1):
    val = (val*n) % M
  print(val)