import sys
input = sys.stdin.readline
from collections import defaultdict, deque

def dijkstra(N, g, start_v):
    q = deque([[0, start_v]])
    for line in g[start_v]:
        q.append(line)
    # print(start_v, target_v, heap)

    dist = [float("INF")]*(N+1)
    dist[start_v] = 0
    # print(g)

    while q:
        dist_sum_to_v, v = q.popleft()
        for dist_to_next_v, next_v in g[v]:
            if dist[next_v] > dist_sum_to_v + dist_to_next_v:
                dist[next_v] = dist_sum_to_v + dist_to_next_v
                q.append([dist_sum_to_v + dist_to_next_v, next_v])

    return dist

def solve():
    N, E = map(int, input().split())

    g = defaultdict(list)
    for _ in range(E):
        a, b, c = map(int, input().split())
        g[a].append([c, b])
        g[b].append([c, a])
    # print(g)

    v1, v2 = map(int, input().split())
    # print(v1, v2)

    from_1 = dijkstra(N, g, 1)
    from_v1 = dijkstra(N, g, v1)
    from_v2 = dijkstra(N, g, v2)
    # print(from_1, from_v1, from_v2)

    ans = min(from_1[v1]+from_v1[v2]+from_v2[N], from_1[v2]+from_v2[v1]+from_v1[N])
    print(ans if ans != float("INF") else -1)

solve()