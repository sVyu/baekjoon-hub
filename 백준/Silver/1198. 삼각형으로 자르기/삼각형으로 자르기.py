N = int(input())
ans = 0

def cal_s(x1, y1, x2, y2, x3, y3):
    return abs((x1*y2+x2*y3+x3*y1) - (x1*y3+x2*y1+x3*y2))/2

pts = [list(map(int, input().split())) for _ in range(N)]
for a in range(N-2):
    for b in range(N-1):
        for c in range(N):
            x1, y1 = pts[a]
            x2, y2 = pts[b]
            x3, y3 = pts[c]
            ans = max(ans, cal_s(x1, y1, x2, y2, x3, y3))

print(ans)