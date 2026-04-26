def gcd(a, b):
    while b > 0:
        a, b = b, a%b
    return a

def lcm(a, b):
    return a*b//gcd(a, b)

def solve():
    N = int(input())
    ns = [list(map(int, input().split())) for _ in range(N)]

    numerators = [ns[i][0] for i in range(N)]
    denominators = [ns[i][1] for i in range(N)]
    # print(numerators)
    # print(denominators)

    lcm_denominators = denominators[0]
    for d in denominators[1:]:
        lcm_denominators = lcm(lcm_denominators, d)
        # print(lcm_denominators)

    lcm_numerators = lcm_denominators//denominators[0]*numerators[0]
    for idx in range(1, N):
        lcm_numerators = gcd(lcm_numerators, (lcm_denominators//denominators[idx])*numerators[idx])

    gcd_val = gcd(lcm_numerators, lcm_denominators)
    print(lcm_numerators//gcd_val, lcm_denominators//gcd_val)

solve()