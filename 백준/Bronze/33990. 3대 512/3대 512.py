import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    ans = 601

    for _ in range(n):
        val = sum(map(int, input().split()))
        if(val < 512): continue
        ans = min(ans, val)

    print(ans if ans != 601 else -1)

solve()