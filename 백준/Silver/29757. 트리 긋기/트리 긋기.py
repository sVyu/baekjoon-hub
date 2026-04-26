import sys
input = sys.stdin.readline
from heapq import heapify, heappop

N = int(input())
ps = [list(map(int, input().split())) for _ in range(N)]
dists = [0]*(N*(N-1)//2)

# cal_dist
def c_d(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    # 부동소수점 오차 때문에 sqrt 생략
    return (x2-x1)**2+(y2-y1)**2

idx = 0
for i in range(N-1):
    for j in range(i+1, N):
        # dists.append([c_d(ps[i], ps[j]), i+1, j+1])
        dists[idx] = [c_d(ps[i], ps[j]), i+1, j+1]
        idx += 1
heapify(dists)
# print(dists)

parent = [i for i in range(N+1)]

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(a, b):
    a = find(a)
    b = find(b)

    if a > b:
        parent[a] = b
    else:
        parent[b] = a

ans = [0]*(N-1)
idx = 0
while dists:
    d, p1, p2 = heappop(dists)
    # print("!", d, p1, p2)

    if find(p1) != find(p2):
        # ans.append([p1, p2])
        ans[idx] = [p1, p2]
        idx += 1
        union(p1, p2)

# print(ans)
for a in ans:
    print(*a)