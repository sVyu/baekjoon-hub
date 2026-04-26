def cal_factorial(num):
    if num <= 1: return 1
    else: 
        ans = 1
        for i in range(num, 1, -1):
            ans *= i
        return ans
    
def solve():
    n, k = map(int, input().split())
    ans = cal_factorial(n)//(cal_factorial(k)*cal_factorial(n-k))
    print(ans)

solve()