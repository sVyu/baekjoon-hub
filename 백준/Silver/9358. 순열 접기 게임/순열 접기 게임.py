for i in range(int(input())):
  N = int(input())
  ns = list(map(int, input().split()))
  while len(ns) > 2:
    l, r = 0, len(ns)-1
    ts = []
    while l <= r:
      ts.append(ns[l]+ns[r])
      l += 1
      r -= 1
    ns = ts
  print(f'Case #{i+1}: ', end='')
  print("Alice") if ns[0] > ns[1] else print("Bob")