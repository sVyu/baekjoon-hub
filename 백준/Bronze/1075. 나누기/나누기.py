N, F = int(input()), int(input())

N = (N//100)*100
while N % F != 0:
    N += 1

print('{:0>2}'.format(N%100))