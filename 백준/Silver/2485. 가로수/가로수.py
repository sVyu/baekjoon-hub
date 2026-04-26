import sys
input = sys.stdin.readline

def gcd(a,b):
    while b > 0:
        a, b = b, a%b
    return a

N = int(input())
ns = sorted([int(input()) for _ in range(N)])
# print(ns)
gabs = [ns[i+1]-ns[i] for i in range(N-1)]
# print(gabs)

total_gcd = gabs[0]
for g in gabs[1:]:
    total_gcd = gcd(total_gcd, g)
# print(total_gcd)

ans = 0
for g in gabs:
    ans += (g - total_gcd) // total_gcd
print(ans)