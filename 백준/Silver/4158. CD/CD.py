import sys
input = sys.stdin.readline

N, M = map(int, input().split())
while N != 0 and M != 0:
  nset = set([int(input()) for _ in range(N)])

  ans = 0
  for _ in range(M):
    if int(input()) in nset:
      ans += 1

  print(ans)
  N, M = map(int, input().split())