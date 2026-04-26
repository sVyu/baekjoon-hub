import sys
input = sys.stdin.readline
from collections import defaultdict

d = defaultdict(int)
for _ in range(int(input())):
    Xi, Ti, Ci = map(int, input().split())
    d[Xi-Ti] += Ci

print(max(d.values()))