def gcd(a, b):
    while b > 0:
        a, b = b, a%b
    return a

def lcm(a, b):
    return a*b//gcd(a, b)

def sieve(a, b):
    s = [True]*(max(a, b)+1)
    len_s = len(s)
    for i in range(2, len_s):
        if s[i]:
            for ii in range(2*i, len_s, i):
                s[ii] = False
    return [i for i in range(2, len_s) if s[i]]

def solve():
    a, b, L = list(map(int, input().split()))
    if L % lcm(a,b) != 0:
        print(-1)
        return

    primes = sieve(a, b)
    # print(primes)

    c = 1
    for prime in primes:
        if a * b == 1:
            break

        cnt = 0
        while True:
            can_divide_a, can_divide_b = (a % prime == 0), (b % prime == 0)
            if not (can_divide_a | can_divide_b):
                break

            cnt += 1
            if can_divide_a: a //= prime
            if can_divide_b: b //= prime
            L //= prime # 최소공배수를 만족하므로 조건문 없이 가능
            # print(prime, a, b, L)

        if L % prime == 0:
            while L % prime != 0:
                L //= prime
                cnt += 1
            c *= prime**cnt

    # print(c, L)
    print(c*L)

solve()