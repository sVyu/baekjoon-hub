from sys import stdin
# INF = 100001
INF = int(1e10)

n = int(input())
m = int(input())

graph = {} # key: 정점, value: 정점에 연결된 모든 간선의 정보
dist = [INF]*(n+1)
check = [False]*(n+1)

class Edge:
    def __init__(self, en, cost):
        self.en = en
        self.cost = cost

# graph 정보 입력
for i in range(1, n+1):
    graph[i] = []
for _ in range(m):
    node1, node2, cost = map(int, stdin.readline().split())
    graph[node1].append(Edge(node2, cost))

start, end = map(int, input().split())

def dijkstra(start, end):
    dist[start] = 0
    for _ in range(n-1):
        m = INF + 1
        x = -1
        # 방문하지 않으면서 dist가 최소인 정점을 찾는중, x가 우리가 선택한 정점
        for i in range(1, n+1):
            if not check[i] and m > dist[i]:
                m = dist[i]
                x = i
        # print("x", x)

        check[x] = True
        # 선택한 정점 x에 연결된 모든 간선을 조사하여 dist 업데이트
        for i in range(len(graph[x])):
            y = graph[x][i].en
            if dist[y] > dist[x] + graph[x][i].cost:
                dist[y] = dist[x] + graph[x][i].cost

    return dist[end]

print(dijkstra(start, end))