import math

m = int(input())
n = int(input())

sum = 0
for i in range(math.ceil(math.sqrt(m)), math.floor(math.sqrt(n))+1):
    sum += i ** 2

if(sum == 0): print(-1)
else:
    print(sum)
    print(math.ceil(math.sqrt(m)) ** 2)