import sys
input = sys.stdin.readline
from heapq import heappush, heappop

N = int(input())
lines = [list(map(int, input().split())) for _ in range(N)]
lines.sort(key=lambda x:(x[0]))
heap = []

ans, cnt = 0, 0
for now_l, now_r in lines:
    while heap and heap[0] <= now_l:
        heappop(heap)
        cnt -= 1
    heappush(heap, now_r)
    cnt += 1
    ans = max(ans, cnt)

ans = max(ans, cnt)
print(ans)