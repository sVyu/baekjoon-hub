n = int(input())
ans = 0

for i in range(1, int(n**(1/2))+1):
    if n % i == 0:
        ans += i + (n//i)
        if i == (n//i):
            ans -= i

print(ans*5-24)