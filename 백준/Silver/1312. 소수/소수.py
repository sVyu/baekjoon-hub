A, B, N = map(int, input().split())
num = A % B
decimal_list = [0]*1000000

for i in range(N):
    num *= 10
    decimal_list[i] = num // B
    num %= B

# print(A/B)
# print(decimal_list)
print(decimal_list[N-1])