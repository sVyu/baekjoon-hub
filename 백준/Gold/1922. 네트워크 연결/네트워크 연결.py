import sys
input = sys.stdin.readline
from heapq import heapify, heappop

def find_parent(parent, x):
    if parent[x] != x:
        parent[x] = find_parent(parent, parent[x])
    return parent[x]

def combine(parent, a, b):
    a = find_parent(parent, a)
    b = find_parent(parent, b)

    if a > b:
        parent[a] = b
    else:
        parent[b] = a

def solve():
    N = int(input())
    M = int(input())

    lines = [list(map(int, input().split()))[::-1] for _ in range(M)]
    parent = [i for i in range(N+1)]
    heapify(lines)
    # print(lines)

    ans = 0
    while lines:
        cost, a, b = heappop(lines)
        if find_parent(parent, a) != find_parent(parent, b):
            ans += cost
            combine(parent, a, b)
    print(ans)

solve()