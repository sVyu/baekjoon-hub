import sys
input = sys.stdin.readline
from heapq import heappush, heappop

def solve():
    heap = []
    for _ in range(int(input())):
        val = int(input())

        if val == 0:
            print(heappop(heap)[1]) if heap else print(0)
        else:
            heappush(heap, [abs(val), val])

solve()