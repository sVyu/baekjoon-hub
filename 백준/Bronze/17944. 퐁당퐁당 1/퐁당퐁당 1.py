N, T = map(int, input().split())

T = (T-1)%(4*N-2)+1
if T <= 2*N:
  print(T)
else:
  print(4*N-T)