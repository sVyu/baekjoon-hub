d = 0
for _ in range(10):
  p = int(input())
  d = (d+p)%4
 
direction = dict()
direction[0] = "N"
direction[1] = "E"
direction[2] = "S"
direction[3] = "W"
print(direction[d])