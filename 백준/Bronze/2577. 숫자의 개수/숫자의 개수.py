import sys
input = sys.stdin.readline

count_check = [0] * 10

num1 = int(input())
num2 = int(input())
num3 = int(input())
num = num1 * num2 * num3
num_list = list(str(num1 * num2 * num3))

for i in range(len(num_list)):
    count_check[num % 10] += 1
    num //= 10

# print(count_check)
for i in range(10):
    print(count_check[i])