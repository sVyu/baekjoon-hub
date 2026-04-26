def Rev(num):
    return_num, mul_num = 0, 1
    num = list(str(num))

    for i in range(len(num)):
        return_num += int(num[i]) * mul_num
        mul_num *= 10

    return return_num

x, y = map(int, input().split())
print(Rev(Rev(x)+Rev(y)))