import math

def solve():
    a, b, c = map(int, input().split())
    s, v = map(int, input().split())
    l = int(input())

    need = (250-l)*100
    ans = 0

    if((c*v*30) >= need):
        print(math.ceil(need/c))
        return
    else:
        need -= c*v*30
        ans += v*30

    if((b*s*30) >= need):
        print(ans + int(math.ceil(need/b)))
        return
    else:
        need -= b*s*30
        ans += s*30


    print(ans + int(math.ceil(need/a)))

solve()