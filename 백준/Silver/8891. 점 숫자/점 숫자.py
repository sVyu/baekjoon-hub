import sys
input = sys.stdin.readline

ns = [0, 1]
plus = 1
for _ in range(300):
    ns.append(ns[-1]+plus)
    plus += 1
# print(ns)

def cal_p(n):
    idx = 1
    while ns[idx] <= n:
        idx += 1
    idx -= 1

    gap = n-ns[idx]
    return [idx-gap, 1+gap]

def cal_val(x, y):
    idx = x + (y-1)
    return ns[idx] + (y-1)

for _ in range(int(input())):
    a, b = map(int, input().split())
    ax, ay = cal_p(a)
    bx, by = cal_p(b)
    print(cal_val(ax+bx, ay+by))