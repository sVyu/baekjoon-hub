import itertools

ns = list(map(int, input().split()))
while ns[0] != 0:
  for i in itertools.combinations(ns[1:], 6):
    print(*i)
  
  ns = list(map(int, input().split()))
  print()