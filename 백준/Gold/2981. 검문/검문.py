import sys
input = sys.stdin.readline
import math

def gcd(a, b):
    while b > 0:
        a, b = b, a%b
    return a

def divisors(n):
    divs = set({n})
    for i in range(2, math.isqrt(n)+1):
        if n % i == 0:
            divs.add(i)
            divs.add(n//i)
    # print(divs)
    return sorted(divs)

def solve():
    N = int(input())
    ns = [int(input()) for _ in range(N)]
    gaps = [abs(ns[i]-ns[j]) for i in range(N) for j in range(i+1, N)]
    # print(gaps)

    gcd_val = gaps[0]
    for gap in gaps[1:]:
        gcd_val = gcd(gcd_val, gap)
    # print(gcd_val)

    print(*divisors(gcd_val))

solve()