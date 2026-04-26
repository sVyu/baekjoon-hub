import sys
input = sys.stdin.readline

def find_parent(parent, x):
    if parent[x] != x:
        parent[x] = find_parent(parent, parent[x])
    return parent[x]

def union_parent(parent, a, b):
    a = find_parent(parent, a)
    b = find_parent(parent, b)
    if a > b:
        parent[a] = b
    else:
        parent[b] = a

def solve():
    N, M = map(int, input().split())
    edges = [list(map(int, input().split())) for _ in range(M)]
    edges = sorted(edges, key=lambda x:(x[2]))

    parent = [0] * (N+1)
    for i in range(1, N+1):
        parent[i] = i

    result = 0
    max_cost = -1

    for a, b, cost in edges:
        if find_parent(parent, a) != find_parent(parent, b):
            union_parent(parent, a, b)
            result += cost
            max_cost = max(max_cost, cost)

    print(result - max_cost)

solve()