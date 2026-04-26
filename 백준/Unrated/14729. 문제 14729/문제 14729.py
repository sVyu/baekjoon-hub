import sys
input = sys.stdin.readline

N = int(input())
ns = sorted([float(input()) for _ in range(N)])
for i in range(7):
    print('{0:.3f}'.format(ns[i]))