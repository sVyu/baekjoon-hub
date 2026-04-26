import sys
input = sys.stdin.readline
from heapq import heappush, heappop
from collections import defaultdict
from collections import deque

V, E = map(int, input().split())
g = defaultdict(list)
for _ in range(E):
    A, B, C = map(int, input().split())
    g[A].append([C, B])
    g[B].append([C, A])
# print(g)

V_set = set()
V_set.add(1)
heap = []
que = deque()
que.append(1)

ans = 0
for _ in range(V-1):
    u = que.popleft()
    for v in g[u]:
        heappush(heap, v)
    
    # 가장 가중치가 낮은 간선 중에 이미 방문한 점들을 연결하는 간선은 pop
    while heap[0][1] in V_set:
        heappop(heap)
    
    # 가장 가중치가 낮은 간선의 가중치와 정점 번호에 대해서
    val, v = heappop(heap)
    ans += val
    que.append(v)
    V_set.add(v)

print(ans)