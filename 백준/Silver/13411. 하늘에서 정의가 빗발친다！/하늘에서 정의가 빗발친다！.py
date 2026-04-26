import math
import sys
input = sys.stdin.readline

N = int(input())
ns = [list(map(int, input().split())) for _ in range(N)]
ps = [[math.sqrt(ns[i][0]**2+ns[i][1]**2)/ns[i][2], i+1] for i in range(N)]
ps.sort(key=lambda x:(x[0], x[1]))
print(*[ps[i][1] for i in range(N)], sep='\n')