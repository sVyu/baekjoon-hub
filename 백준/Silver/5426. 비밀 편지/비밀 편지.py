import math

for _ in range(int(input())):
    s = list(input())
    k = math.isqrt(len(s))

    for i in range(k-1, -1, -1):
        for j in range(k):
            print(s[i+k*j], end='')
    print()