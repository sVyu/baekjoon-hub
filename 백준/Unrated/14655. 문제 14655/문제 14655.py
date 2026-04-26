N = int(input())

def abs_int(n):
  return abs(int(n))

ns1 = list(map(abs_int, input().split()))
ns2 = list(map(abs_int, input().split()))
print(sum(ns1)+sum(ns2))