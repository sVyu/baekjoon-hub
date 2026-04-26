def f(n):
  a = 1
  for i in range(2, n+1):
    a *= i
  return a

def solve():
  a, b = map(int, input().split())
  # a-1, b-1
  print(f(a-1)//(f(a-b)*f(b-1)))
  
solve()