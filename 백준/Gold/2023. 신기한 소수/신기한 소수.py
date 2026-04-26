def make_sieve(n):
    s = [False, False] + [True]*(n-1)
    for i in range(1, n+1):
        if s[i]:
            for ii in range(2*i, n+1, i):
                s[ii] = False

    return [i for i in range(n+1) if s[i]]

def check_prime(N, s):
    for div_num in s:
        if N <= div_num:
            break

        elif N % div_num == 0:
            return False

    return True

def solve():
    N = int(input())

    cnt = 1
    prime_nums = [2, 3, 5, 7]
    s = make_sieve(min(10**N, 10000))
    # print(s)

    while cnt < N:
        new_prime_nums = []
        for pn in prime_nums:
            for k in range(1, 10, 2):
                if check_prime(pn*10 + k, s):
                    new_prime_nums.append(pn*10 + k)

        prime_nums = new_prime_nums
        cnt += 1

    print(*prime_nums, sep='\n')

solve()