N = int(input())

def solve():
    if N == 1:
        print(0)
        return

    # 에라토스테네스의 체
    limit = int(N+1)
    sieves = [True] * limit
    for i in range(2, limit):
        if sieves[i] == True:
            for ii in range(2*i, limit, i):
                sieves[ii] = False

    # 소수 list
    primes = []
    for i in range(2, limit):
        if sieves[i] == True:
            primes.append(i)
    # print(primes)

    # ans 계산
    l, r = 0, 0
    now_sum = primes[0]
    len_primes = len(primes)
    ans = 0
    while l <= r:
        if now_sum < N:
            if r >= len_primes-1:
                break
            else:
                r += 1
                now_sum += primes[r]
        elif now_sum > N:
            now_sum -= primes[l]
            l += 1
        else: # now_sum == N
            ans += 1
            now_sum -= primes[l]
            l, r = l+1, r
        # print(l, r)
    print(ans)

solve()