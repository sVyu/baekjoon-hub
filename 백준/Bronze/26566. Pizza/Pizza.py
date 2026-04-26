import sys
input = sys.stdin.readline
import math

for _ in range(int(input())):
    A1, P1 = map(int, input().split())
    R1, P2 = map(int, input().split())
    pi = math.pi

    if A1 // P1 < R1*(pi**2)//P2:
        print("Whole pizza")
    else:
        print("Slice of pizza")