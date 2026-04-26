import sys
input = sys.stdin.readline

def prime_check(num):
    if num == 1 : return False
    elif num == 2 : return True
    elif num % 2 == 0 : return False
    else:
        for i in range(3, num//3 +1, 2):
            if num % i == 0 : return False
        return True

def solve():
    m = int(input())
    n = int(input())
    sum, min_prime_num = 0, -1

    for i in range(m, n+1):
        if prime_check(i) == True:
            sum += i
            if min_prime_num == -1:
                min_prime_num = i

    if min_prime_num == -1: print(-1)
    else: print(sum, min_prime_num, sep='\n')

solve()