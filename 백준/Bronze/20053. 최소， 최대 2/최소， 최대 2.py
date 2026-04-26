import sys
input = sys.stdin.readline

for _ in range(int(input())):
  n = int(input())
  zs = list(map(int, input().split()))
  
  print(min(zs), max(zs))