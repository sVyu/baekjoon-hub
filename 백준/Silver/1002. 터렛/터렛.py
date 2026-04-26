import sys
input = sys.stdin.readline

for _ in range(int(input())):
    x1, y1, r1, x2, y2, r2 = map(int, input().split())
    if x1 == x2 and y1 == y2:
        if r1 == r2 :
            print(-1)
        else:
            print(0)
        continue

    squared_dist = (x2-x1)**2+(y2-y1)**2
    if squared_dist > (r2+r1)**2:
        print(0)
    elif squared_dist == (r2+r1)**2:
        print(1)
    elif abs(r2-r1)**2 < squared_dist < (r2+r1)**2:
        print(2)
    elif abs(r2-r1)**2 == squared_dist:
        print(1)
    else:
        print(0)