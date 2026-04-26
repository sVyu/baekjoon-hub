def factorial(num):
    if num <= 1:
        return 1
    else:
        val = 1
        for i in range(num, 1, -1):
            val *= i
        return val

def solve():
    n, m = map(int, input().split())
    print(factorial(n)//(factorial(m)*factorial(n-m)))

solve()