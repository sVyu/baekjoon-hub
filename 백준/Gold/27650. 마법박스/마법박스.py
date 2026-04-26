import sys
input = sys.stdin.readline

def make_sieve(sieve, l, r):
    for i in range(l, r+1):
        if sieve[i]:
            for j in range(2*i, r+1, i):
                sieve[j] = False
    return sieve

def solve():
    N = int(input().rstrip())
    ans = -1
    
    s = [False, False] + [True]*(N-1)
    s = make_sieve(s, 2, N)
    primes = [idx for idx in range(len(s)) if s[idx]]

    l, r = 0, len(primes)-1
    # cnt = 1

    while l <= r:
        mid = (l+r)//2
        print("?", primes[mid])
        sys.stdout.flush()
        # print("cnt", cnt)
        # cnt += 1

        res = int(input().rstrip())
        if res == 1:    # 다 있음
            l = mid+1

        else:           # X
            ans = primes[mid]
            r = mid-1

    print("!", ans)
    sys.stdout.flush()

solve()