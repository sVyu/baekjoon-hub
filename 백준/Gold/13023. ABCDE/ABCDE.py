import sys
input = sys.stdin.readline

def dfs(graph, visited_list, n, num):
    visited_list[n] = True
    # print(visited_list)
    if num == 4:
        print(1)
        exit()
    
    for new_n in graph[n]:
        if visited_list[new_n] == False:
            dfs(graph, visited_list, new_n, num+1)

    visited_list[n] = False

def solve():
    N, M = map(int, input().split())
    graph = [[] for _ in range(N)]
    visited_list = [False] * N
    for _ in range(M):
        a, b = map(int, input().split())
        graph[a].append(b)
        graph[b].append(a)
    # print(graph)

    for n in range(N):
        # print(n)
        dfs(graph, visited_list, n, 0)
    print(0)

solve()