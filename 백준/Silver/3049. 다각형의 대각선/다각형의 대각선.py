def fac(n):
    val = 1
    for k in range(2, n+1):
        val *= k
    return val

def solve():
    N = int(input())
    print(fac(N)//(fac(N-4)*fac(4)))

solve()