import math

A1, P1 = map(int, input().split())
R1, P2 = map(int, input().split())

if math.pi*(R1**2)*P1 > A1*P2:
  print("Whole pizza")
else:
  print("Slice of pizza")