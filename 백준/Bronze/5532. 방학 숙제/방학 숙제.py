import math

L = int(input())
A, B, C, D = [int(input()) for _ in range(4)]
# print(A, B, C, D)
print(L - max(math.ceil(A/C), math.ceil(B/D)))