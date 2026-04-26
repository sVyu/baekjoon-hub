def gcd(a, b):
  while b > 0:
    a, b = b, a % b
  return a

N = int(input())
ns = list(map(int, input().split()))

for n in ns[1:]:
  gcd_val = gcd(ns[0], n)
  print(f'{ns[0]//gcd_val}/{n//gcd_val}')