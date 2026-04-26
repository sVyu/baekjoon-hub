import sys
input = sys.stdin.readline
N, M, Q = map(int, input().split())
ns = [0]*N
ms = [0]*M
for _ in range(Q):
    k, c, v = map(int, input().split())
    if k == 1:
        ns[c-1] += v
    else:
        ms[c-1] += v
# print(ns, ms)

for i in range(N):
    for j in range(M):
        print(ns[i]+ms[j], end=' ')
    print()