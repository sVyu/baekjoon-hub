import sys
input = sys.stdin.readline
from heapq import heappush, heappop

N = int(input())

m = [list(map(int, input().split())) for _ in range(N)]
m = sorted(m, key=lambda x:(x[1], x[2]))
# for x in range(N):
#     print(m[x])

# heap -> 종료시간을 담은 우선순위 큐 
heap = []
# cnt : 필요한 강의실의 수
cnt = 0
for i in range(N):
    if not heap:
        cnt += 1
        heappush(heap, m[i][2])
    else: # 기존 방이 있음
        # m : (강의 코드, 시작 시간, 종료시간)
        if heap[0] <= m[i][1]:
            heappop(heap)
        # 강의실이 하나 더 필요해
        else:
            cnt += 1

        heappush(heap, m[i][2])

print(cnt)