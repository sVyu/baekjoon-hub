n, d = map(int, input().split())

def solve():
    for i in range(10**(n-1), 10**n):
        if(i % d ==0):
            return i
    return "No solution"

print(solve())