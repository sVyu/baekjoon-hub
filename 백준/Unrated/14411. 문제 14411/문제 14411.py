import sys
input = sys.stdin.readline

N = int(input())
pts = [list(map(int, input().split())) for _ in range(N)]
pts.sort(key=lambda x:(-x[0]))
# print(pts)

ans = 0
pre_x, pre_y = int(1e7), 0
for x, y in pts:
    ans += (pre_x-x)*pre_y
    pre_x = x
    if pre_y < y:
        pre_y = y
    # print(ans, pre_y)

ans += pts[-1][0]*pre_y
print(ans)