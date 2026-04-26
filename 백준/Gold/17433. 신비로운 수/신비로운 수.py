import sys
input = sys.stdin.readline

def gcd(a, b):
    while b != 0:
        a, b = b, a%b
    return a

def all_same(ns):
    c = True
    for n in ns[1:]:
        if n != ns[0]:
            c = False
            break
    return c

def solve():
    for _ in range(int(input())):
        N = int(input())
        ns = list(map(int, input().split()))
        if all_same(ns):
            print('INFINITY')
            continue

        new_ns = [ns[i]-ns[0] for i in range(1, N)]
        # print(new_ns)

        ans = new_ns[0]
        for n in new_ns[1:]:
            ans = gcd(ans, n)

        print(abs(ans))

solve()