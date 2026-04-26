import sys
from collections import deque
input = sys.stdin.readline

def par_bfs(par_graph, kid_graph, que, visited, end_num):
    while que:
        point, dist = que.popleft()
        # 부모 출발 (각 사람의 부모는 최대 한 명만 주어진다)
        for i in range(len(kid_graph[point])):
            if kid_graph[point][i] not in visited:
                if kid_graph[point][i] == end_num:
                    return dist+1
                else:
                    que.append([kid_graph[point][i], dist+1])
                    visited.append(kid_graph[point][i])

        # 자식 출발
        if par_graph[point] and par_graph[point][0] not in visited:
            if par_graph[point][0] == end_num:
                return dist+1
            else:
                que.append([par_graph[point][0], dist+1])
                visited.append(par_graph[point][0])
    return -1

def solve():
    n = int(input())
    start_num, end_num = map(int, input().split())

    par_graph = [[] for _ in range(n+1)]
    kid_graph = [[] for _ in range(n+1)]
    for _ in range(int(input())):
        x, y = map(int, input().split())
        par_graph[y].append(x)
        kid_graph[x].append(y)
    # print(par_graph, kid_graph)

    que = deque([[start_num, 0]])
    visited = [start_num]
    print(par_bfs(par_graph, kid_graph, que, visited, end_num))
    
solve()