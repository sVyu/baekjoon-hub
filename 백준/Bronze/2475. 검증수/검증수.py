def str_to_squared_num(num):
    return int(num) ** 2

print(sum(map(str_to_squared_num, input().split())) % 10)