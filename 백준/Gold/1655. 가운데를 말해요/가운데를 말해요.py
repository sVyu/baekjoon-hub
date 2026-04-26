import sys
input = sys.stdin.readline
from heapq import heappush, heappop

maxq, minq = [], []
for i in range(int(input())):
    n = int(input())
    if i % 2 == 0:
        heappush(maxq, -n)
    else:
        heappush(minq, n)

    if minq and (-maxq[0]) > minq[0]:
        tmax = -heappop(maxq)
        heappush(maxq, -heappop(minq))
        heappush(minq, tmax)

    print(-maxq[0])