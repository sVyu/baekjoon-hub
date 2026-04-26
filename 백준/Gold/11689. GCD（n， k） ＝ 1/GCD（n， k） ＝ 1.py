import math

def prime_check(n):
    if n == 1: return False
    elif n == 2: return True
    elif n % 2 == 0: return False
    else:
        for k in range(3, math.isqrt(n)+1, 2):
            if n % k == 0:
                return False
        return True

def solve():
    N = int(input())

    if N == 1:
        print(1)
        return
    elif prime_check(N):
        print(N-1)
        return

    ans = N

    # 약수 중에 소수인 수들 모아서 sort
    ps = []
    sqrt_n = math.isqrt(N)
    for k in range(2, sqrt_n+1):
        if N % k == 0:
            if k == sqrt_n and prime_check(k):
                ps.append(k)
                break
            for t in [k, N//k]:
                if prime_check(t):
                    ps.append(t)
    ps = sorted(ps)
    # print(ps)

    ans = N
    for p in ps:
        if N % p == 0:
            ans -= ans//p

    print(ans)

solve()