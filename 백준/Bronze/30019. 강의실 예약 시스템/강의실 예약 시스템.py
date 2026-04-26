import sys
input = sys.stdin.readline

N, M = map(int, input().split())
classes = [0]*(N+1)

for _ in range(M):
    k, s, e = map(int, input().split())
    if classes[k] <= s:
        print("YES")
        classes[k] = e
    else:
        print("NO")