import sys
input = sys.stdin.readline
from collections import defaultdict

N = int(input())
A = list(map(int, input().split()))

dd = defaultdict(int)

for a in A:
    dd[a] += 1
# print(dd)

ans = 1
for val in dd.values():
    ans *= (val+1)

print((ans-1)%(int(1e9)+7))