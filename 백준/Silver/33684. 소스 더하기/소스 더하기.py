import sys
input = sys.stdin.readline

def solve():
    n, k = map(int, input().split())
    zs = sorted(list(map(int, input().split())))

    if(zs[-1] > k):
        print(0)
    elif(zs[0] <= 0):
        print(-1)
    else:
        ans = 0
        base = zs[0]
        for z in zs[1:]:
            ans += (k-z)//base
        print(ans+1)

solve()