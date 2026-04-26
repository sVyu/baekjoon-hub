def gcd(n, m):
    while m > 0:
        n, m = m, n%m
    return n

n, m = map(int, input().split(':'))
gcd_num = gcd(n, m)
print(n//gcd_num, ":", m//gcd_num, sep='')