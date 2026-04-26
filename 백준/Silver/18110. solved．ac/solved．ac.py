import sys
input = sys.stdin.readline

def roundUp(n):
    if (n - int(n)) >= 0.5:
        return int(n)+1
    else:
        return int(n)

def solve():
    n = int(input())
    if n == 0:
        print(0)
        return

    ns = sorted([int(input()) for _ in range(n)])
    # cut_val
    cv = roundUp(n*0.15)
    # print(cv)
    # print(sum(ns[cv:n-cv])/(n-2*cv))
    print('{0:d}'.format(roundUp(sum(ns[cv:n-cv])/(n-2*cv))))

solve()