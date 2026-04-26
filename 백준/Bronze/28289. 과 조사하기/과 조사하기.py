cnts = [0]*4
for _ in range(int(input())):
  a, b, _ = map(int, input().split())
  if a <= 1:
    cnts[0] += 1
  elif b <= 2:
    cnts[1] += 1
  elif b <= 3:
    cnts[2] += 1
  else:
    cnts[3] += 1
 
for i in [1,2,3,0]:
  print(cnts[i])