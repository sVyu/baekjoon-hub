N, M, K = map(int, input().split())

n1, times1 = 1, 0
while n1*2 <= K:
    n1 *= 2
    times1 += 1

n2, times2 = 1, 0
while n2 < N:
    n2 *= 2
    times2 += 1

# print(n1, times1, n2, times2)
print(min(times1+M, times2))