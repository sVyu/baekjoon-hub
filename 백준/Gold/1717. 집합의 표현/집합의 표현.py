import sys
input = sys.stdin.readline
sys.setrecursionlimit(int(1e7))

def find_parent(parent, x):
    if parent[x] != x:
        parent[x] = find_parent(parent, parent[x])

    return parent[x]

def union_parent(parent, a, b):
    a = find_parent(parent, a)
    b = find_parent(parent, b)
    if a < b:
        parent[b] = a
    else:
        parent[a] = b

def solve():
    n, m = map(int, input().split())

    parent = [i for i in range(n+1)]
    # print(parent)

    for _ in range(m):
        ops, a, b = list(map(int, input().split()))
        if ops == 0:
            if a != b:
                union_parent(parent, a, b)

        else:
            print("YES") if find_parent(parent, a) == find_parent(parent, b) else print("NO")

solve()