import sys
input = sys.stdin.readline

N, M = map(int, input().split())
ns = [list(input().split()) for _ in range(N)]
for i in range(N):
    ns[i][1] = int(ns[i][1])
# print(ns)

for _ in range(M):
    target = int(input())
    l, r = 0, N-1
    ans = 0

    while l <= r:
        mid = (l+r)//2
        if target <= ns[mid][1]:
            ans = mid
            r = mid-1
        else:
            l = mid+1

    print(ns[ans][0])