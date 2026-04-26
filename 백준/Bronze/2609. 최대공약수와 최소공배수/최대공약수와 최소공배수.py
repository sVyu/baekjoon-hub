n, m = map(int, input().split())

# 최대공약수 - 유클리드 호제법
def gcd(a, b):
    while(b!= 0): a, b = b, a % b
    return a

# 최소공배수
def lcm(a, b):
    return a * b // gcd(a,b)

print(gcd(n, m))
print(lcm(n, m))