import sys

lines = sys.stdin.readlines()
for line in lines:
    n, s = map(int, line.rstrip().split())
    print(s//(n+1))