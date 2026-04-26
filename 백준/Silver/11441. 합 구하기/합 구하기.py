import sys
input = sys.stdin.readline

N = int(input())
ns = list(map(int, input().split()))

sums = [0]*(N+1)
for i in range(1, N+1):
    sums[i] = sums[i-1]+ns[i-1]
# print(sums)

for _ in range(int(input())):
    a, b = map(int, input().split())
    print(sums[b]-sums[a-1])