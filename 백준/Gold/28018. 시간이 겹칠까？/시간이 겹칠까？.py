import sys
input = sys.stdin.readline

N = int(input())
lmt = int(1e6)+1
check = [0]*(lmt+1)
sums = [0]*lmt

for _ in range(N):
    S, E = map(int, input().split())
    check[S] += 1
    check[E+1] -= 1

for i in range(lmt):
    sums[i] = sums[i-1]+check[i]

input()
for n in map(int, input().split()):
    print(sums[n])