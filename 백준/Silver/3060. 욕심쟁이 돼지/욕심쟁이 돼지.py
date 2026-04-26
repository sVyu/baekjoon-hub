import sys
input = sys.stdin.readline

for _ in range(int(input())):
  ans = 1
  n = int(input())
  k = sum(map(int, input().split()))  

  while k <= n:
    k *= 4
    ans += 1 

  print(ans)