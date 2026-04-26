def solve():
  N = int(input())
  board = [list(map(int, input().split())) for _ in range(N)]

  cnts = [0]*(N**2+1)
  k = sum(board[0])

  for x in range(N):
    for y in range(N):
      cnts[board[x][y]] += 1
 
  for i in range(1, N**2+1):
    if cnts[i] != 1:
      print('FALSE')
      return

  for x in range(1, N):
    if k != sum(board[x]):
      print('FALSE')
      return

  tmp = 0
  for y in range(N):
    tmp = sum(board[x][y] for x in range(N))
    if k != tmp:
      print('FALSE')
      return
  
  tmp = sum(board[x][x] for x in range(N))
  if k != tmp:
    print('FALSE')
    return
    
  tmp = sum(board[x][N-1-x] for x in range(N))
  if k != tmp:
    print('FALSE')
    return
 
  print('TRUE')
  
solve()