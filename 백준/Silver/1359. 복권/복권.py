def factorial(num):
    if num <= 1:
        return 1
    else:
        val = 1
        for i in range(num, 1, -1):
            val *= i
        return val

def combinations(num1, num2):
    return factorial(num1) // (factorial(num2) * factorial(num1 - num2))

def solve():
    N, M, K = map(int, input().split())
    
    sub_val = 0
    for k in range(K):
        sub_val += combinations(N, M) * combinations(M, k) * combinations(N-M, M-k)
    print(1 - sub_val/combinations(N, M)**2)

solve()