import sys
input = sys.stdin.readline
sys.setrecursionlimit(int(1e6))

def should_be_early_adaptor_check(v):
    should_be_early_adaptor = False
    for u in g[v]:
        if not visited[u]:
            visited[u] = True
            should_be_early_adaptor |= should_be_early_adaptor_check(u)
    if not should_be_early_adaptor: ans[v] = 0
    return not should_be_early_adaptor

N = int(input())
g = [[] for _ in range(N+1)]
for _ in range(N-1):
    u, v = map(int, input().split())
    g[u].append(v)
    g[v].append(u)
# print(g)

ans = [0] + [1]*N
visited = [True, True] + [False]*(N-1)
should_be_early_adaptor_check(1)
print(sum(ans))