from heapq import heapify, heappush, heappop

def solve():
    n = int(input())
    target = int(input())
    
    heap = [-int(input()) for _ in range(n-1)]
    heapify(heap)
    # print(heap)

    ans = 0
    while(heap and (target <= -heap[0])):
        # print(target, -heap[0])
        heappush(heap, heappop(heap)+1)
        target += 1
        ans += 1

    print(ans)

solve()