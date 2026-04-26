import sys
input = sys.stdin.readline

for _ in range(int(input())):
    x1, y1, x2, y2 = map(int, input().split())
    ans = 0
    for _ in range(int(input())):
        cx, cy, r = map(int, input().split())
        cnt = 0
        for tx, ty in [[x1, y1], [x2, y2]]:
            if (tx-cx)**2+(ty-cy)**2 < r**2:
                cnt += 1
        if cnt == 1:
            ans += 1
    print(ans)