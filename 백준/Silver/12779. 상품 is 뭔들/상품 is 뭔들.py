import math

def gcd(a, b):
    while b > 0:
        a, b = b, a%b
    return a

def solve():
    a, b = map(int, input().split())
    # k = int(math.sqrt(b)) - int(math.sqrt(a))
    k = math.isqrt(b) - math.isqrt(a)
    gcd_val = gcd(k, b-a)
    print(f'{k//gcd_val}/{(b-a)//gcd_val}' if k != 0 else 0)

solve()