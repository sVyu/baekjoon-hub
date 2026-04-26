num = int(input())
num_list = [int(input()) for _ in range(num)]

for i in range(len(num_list)):
    value = num_list[i]
    print(value//25, end=' ')
    value %= 25
    print(value//10, end=' ')
    value %= 10
    print(value//5, end=' ')
    value %= 5
    print(value//1)