n, k = map(int, input().split())
# from 1 to n//2
for i in range(1, n//2+1):
    if n % i == 0:
        k -= 1
        if k == 0:
            print(i)
            quit()
# n % n == 0
k -= 1
if k == 0: print(n)
else: print(0)