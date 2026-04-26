import math

def gcd(a, b):
    while b > 0:
        a, b = b, a % b
    return a

def solve():
    R, G = map(int, input().split())
    divisor = gcd(R, G)
    # print(divisor)

    for i in range(1, math.isqrt(divisor)+1):
        if divisor % i == 0:
            print(i, R//i, G//i)
            if i != divisor//i:
                div_val = divisor//i
                print(div_val, R//div_val, G//div_val)

solve()