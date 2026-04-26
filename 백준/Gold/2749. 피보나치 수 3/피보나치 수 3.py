# 9471 피사노 주기를 먼저 풀어야 가능
num = int(input())
fibonacci_list = [0, 1]

for i in range(2, 1500001):
    fibonacci_list.append((fibonacci_list[i-1] + fibonacci_list[i-2]) % 1000000)

print(fibonacci_list[num % 1500000])