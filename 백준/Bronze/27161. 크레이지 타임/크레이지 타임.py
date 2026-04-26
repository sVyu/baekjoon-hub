import sys
input = sys.stdin.readline

alpha = 1
now_hr = 1
for _ in range(int(input())):
    card, n = map(str, input().split())
    n = int(n)
    ans = "NO"

    if card == 'HOURGLASS':
        if now_hr != n:
            alpha *= -1
    else:
        if now_hr == n:
            ans = "YES"
    
    print(now_hr, ans)
    now_hr = (now_hr + alpha -1) % 12 +1