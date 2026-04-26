import sys
input = sys.stdin.readline

N = int(input())
parent = [i for i in range(N+1)]

def find_parent(x):
    if x != parent[x]:
        parent[x] = find_parent(parent[x])
    return parent[x]

def union_parent(a, b):
    a = find_parent(a)
    b = find_parent(b)

    if a > b:
        parent[a] = b
    else:
        parent[b] = a

def solve():
    for _ in range(N-2):
        a, b = map(int, input().split())
        union_parent(a, b)
    # print(parent)

    for i in range(2, N+1):
        find_parent(i)

    for i in range(2, N+1):
        if parent[i] != 1:
            print(1, i)
            break

solve()