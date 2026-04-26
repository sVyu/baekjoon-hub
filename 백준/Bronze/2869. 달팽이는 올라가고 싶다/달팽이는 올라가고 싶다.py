import math
import sys

a, b, v = map(int, sys.stdin.readline().split())
v -= a

print(math.ceil(v/(a-b)) + 1)