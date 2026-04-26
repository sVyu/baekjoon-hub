def solve():
  N, K = map(int, input().split())
  s = [True]*(N+1)
  
  cnt = 0  
  for i in range(2, N+1):
    if s[i]:
      for ii in range(i, N+1, i):
        if s[ii]:
          cnt += 1
          if cnt == K:
            print(ii)
            return
          s[ii] = False
  
solve()