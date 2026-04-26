import sys
input = sys.stdin.readline

def solve():
    ring = input().rstrip()
    ans = 0
    for _ in range(int(input())):
        target = str(input().rstrip())
        target *= 2
        # print(target)
        if ring in target:
            ans += 1
    print(ans)

solve()