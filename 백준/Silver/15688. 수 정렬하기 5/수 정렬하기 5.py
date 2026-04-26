import sys
input = sys.stdin.readline

ns = [int(input()) for _ in range(int(input()))]
for n in sorted(ns):
  print(n)