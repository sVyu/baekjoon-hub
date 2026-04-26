N = int(input())
ns = [list(map(int, input().split())) for _ in range(N)]
global ans
ans = 0

def cnt():
    return sum([1 if ns[i][0] <= 0 else 0 for i in range(N)])

def btr(i):
    global ans
    if i >= N:
        ans = max(ans, cnt())
        return

    if ns[i][0] <= 0:
        btr(i+1)
        return

    not_break_alone = True
    for j in range(N):
        if i != j and ns[j][0] > 0:
            not_break_alone = False
            ns[i][0] -= ns[j][1]
            ns[j][0] -= ns[i][1]
            btr(i+1)
            ns[i][0] += ns[j][1]
            ns[j][0] += ns[i][1]

    if not_break_alone:
        btr(i+1)

def solve():
    btr(0)
    print(ans)

solve()