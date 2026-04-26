from heapq import heapify, heappush, heappop

N, H, T = map(int, input().split())
heap = [-int(input()) for _ in range(N)]
heapify(heap)
# print(heap)

H = -H
cnt = 0
while T > 0:
    if heap[0] > H: break
    heappush(heap, min((heappop(heap)+1)//2, -1))
    T -= 1
    cnt += 1

print("YES", cnt, sep='\n') if heap[0] > H else print("NO", -heap[0], sep='\n')