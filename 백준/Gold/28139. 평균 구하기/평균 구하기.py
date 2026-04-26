import sys
input = sys.stdin.readline
import math

def solve():
    N = int(input())
    # points
    pts = [list(map(int, input().split())) for _ in range(N)]
    ans = 0

    for p1 in range(N-1):
        for p2 in range(p1+1, N):
            ans += math.sqrt((pts[p1][0]-pts[p2][0])**2 + (pts[p1][1]-pts[p2][1])**2)

    # print(ans*(N-1)/N)
    print(2*ans/N)

solve()