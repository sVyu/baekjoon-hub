def gcd(a, b):
    while b > 0:
        a, b = b, a % b
    return a

for _ in range(int(input())):
    a, b, x = map(int, input().split())
    print(x//gcd(a,b))