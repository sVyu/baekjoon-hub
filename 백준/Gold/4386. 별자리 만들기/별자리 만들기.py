import sys
input = sys.stdin.readline
from heapq import heapify, heappop
import math

def distance_between_two_points(point1, point2):
    return math.sqrt((point1[0]-point2[0])**2 + (point1[1]-point2[1])**2)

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
    N = int(input())

    xys = [list(map(float, input().split())) for _ in range(N)]
    parent = [i for i in range(N)]

    heap = []
    for i in range(N-1):
        for j in range(i+1, N):
            heap.append([distance_between_two_points(xys[i], xys[j]), i, j])
    heapify(heap)

    ans = 0
    while heap:
        dist, a, b = heappop(heap)
        if find_parent(parent, a) != find_parent(parent, b):
            union_parent(parent, a, b)
            ans += dist

    print(ans)

solve()