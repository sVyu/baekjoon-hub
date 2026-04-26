import sys
input = sys.stdin.readline

N = int(input())
while N:
    ox, ex = 0, 0
    oy, ey = 0, 0

    xs = list(map(int, input().split()))
    ys = list(map(int, input().split()))

    for x in xs:
        if x % 2:   ox += 1
        else:       ex += 1
    for y in ys:
        if y % 2:   oy += 1
        else:       ey += 1

    print(N-min(ox,ey)-min(ex,oy))
    N = int(input())