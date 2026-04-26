import sys
input = sys.stdin.readline

n = int(input())
pts = [list(map(int, input().split())) for _ in range(n)]
pts = [[pts[i][0], pts[i][1], max(abs(pts[i][0]), abs(pts[i][1]))] for i in range(n)]
# print(pts)

ans = [[] for _ in range(n)]
# print(ans)

while True:
    end = True
    for i in range(n):
        x, y, level = pts[i]
        if level == 0:
            continue
        else:
            end = False

        if y == 1 and x > 0:
            pts[i][0] -= 1
            pts[i][1] -= 1
            pts[i][2] -= 1
            ans[i].append('Z')
        # 우측
        elif x == level and -level < y <= level:
            pts[i][1] -= 1
            ans[i].append('X')
        # 하단
        elif y == -level and -level < x <= level:
            pts[i][0] -= 1
            ans[i].append('A')
        # 좌측
        elif x == -level and -level <= y < level:
            pts[i][1] += 1
            ans[i].append('W')
        # 상단
        else:
            pts[i][0] += 1
            ans[i].append('D')

    if end: break

for i in range(n):
    print(*ans[i], sep='')