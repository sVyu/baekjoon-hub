import sys

def solve():
    num = int(sys.stdin.readline())
    ans = 1
    cnt = 0

    while True:
        if num <= ans:
            print(cnt+1)
            break
        else:
            cnt += 1
            ans += cnt*6

solve()