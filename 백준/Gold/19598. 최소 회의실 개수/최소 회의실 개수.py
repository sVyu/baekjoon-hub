import sys
input = sys.stdin.readline
from heapq import heappush, heappop

def solve():
    N = int(input())
    ns = sorted([list(map(int, input().split())) for _ in range(N)])
    # print(ns)

    ans, num_of_meeting_room = 1, 1
    heap = [ns[0][1]]

    for s, e in ns[1:]:
        while heap and s >= heap[0]:
            heappop(heap)
            num_of_meeting_room -= 1

        heappush(heap, e)
        num_of_meeting_room += 1
        ans = max(ans, num_of_meeting_room)

    print(ans)

solve()