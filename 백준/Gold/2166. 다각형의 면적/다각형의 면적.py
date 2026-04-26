import sys
input = sys.stdin.readline

def solve():
    N = int(input())
    points = [list(map(int, input().split())) for _ in range(N)]
    # print(points)

    ans = 0
    x1, y1 = points[0]
    for i in range(1, N-1):
        x2, y2 = points[i]
        x3, y3 = points[i+1]
        ans += ((x1*y2 + x2*y3 + x3*y1) - (y1*x2 + y2*x3 + y3*x1))
    print('{:.1f}'.format(abs(ans)/2))

solve()