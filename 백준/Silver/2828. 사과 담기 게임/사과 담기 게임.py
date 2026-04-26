import sys
input = sys.stdin.readline

N, M = map(int, input().split())
ans = 0
l, r = 1, M
for _ in range(int(input())):
    x = int(input())
    if x < l:
        gab = l-x
        ans += gab
        l, r = l-gab, r-gab
    elif x >= r:
        gab = x-r
        ans += gab
        l, r = l+gab, r+gab

print(ans)