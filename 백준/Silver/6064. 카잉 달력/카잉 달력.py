import sys
input = sys.stdin.readline

def gcd(a, b):
    while b > 0:
        a, b = b, a%b
    return a

def lcm(a, b):
    return a * b // gcd(a, b)

for _ in range(int(input())):
    M, N, x, y = map(int, input().split())
    
    ans = -1
    for i in range(x, lcm(M,N)+1, M):
        if i % N == y:
            ans = i
            break
        elif N == y and (i-N) % N == 0:
            ans = i
            break

    print(ans)