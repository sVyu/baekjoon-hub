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

def rn(n, hw):
    sn = str(n)
    return int(sn+sn[:hw][::-1])

def solve():
    a, b = map(int, input().split())

    # sieves = [True]*10000
    # for i in range(2, 10000):
    #     if sieves[i]:
    #         for ii in range(2*i, 10000, i):
    #             sieves[ii] = False
    # ps = [i for i in range(2, 10000) if sieves[i]]

    for w in range(1, 8, 2):
        bn = 10**(w//2)
        for n in range(bn, 10*bn):
            target = rn(n, w//2)
            if a > target:
                continue
            if target <= b:
                if prime_check(target):
                    print(target)
            else:
                return
            # print(target)

        if w == 1 and a <= 11 <= b:
            print(11)

solve()
print(-1)