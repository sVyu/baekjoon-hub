N = int(input())
for i in range(N):
  print(f'Case #{i+1}:', *list(input().split())[::-1])