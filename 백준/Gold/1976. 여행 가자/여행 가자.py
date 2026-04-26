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
    N, _ = int(input()), int(input())

    routes = [[0]*N] + [list(map(int, input().split())) for _ in range(N)]
    # print(routes)
    parent = [i for i in range(N+1)]
    # print(parent)

    for i in range(1, N+1):
        for j in range(N):
            if routes[i][j] == 1:
                union_parent(parent, i, j+1)
    # print(parent)

    pos = True
    plan = list(map(int, input().split()))
    for v in plan[1:]:
        if find_parent(parent, plan[0]) != find_parent(parent, parent[v]):
        # if parent[plan[0]] != parent[v]:
            pos = False
            break

    print("YES") if pos else print("NO")

solve()