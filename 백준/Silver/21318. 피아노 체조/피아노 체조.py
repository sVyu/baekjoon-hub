import sys
input = sys.stdin.readline

N = int(input())
ns = list(map(int, input().split()))
new_ns = [0] + [1 if (ns[i]>ns[i+1]) else 0 for i in range(N-1)] + [0]
# print(new_ns)

sums = [0]*(N+1)
for i in range(1, N+1):
    sums[i] = sums[i-1]+new_ns[i]
# print(sums)

for _ in range(int(input())):
    x, y = map(int, input().split())
    print(sums[y-1]-sums[x-1])