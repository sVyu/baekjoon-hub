import sys
input = sys.stdin.readline

num = int(input())
num_list = [int(input()) for _ in range(num)]
# print(num_list)

len = 1
while True:
    check_dict = dict()
    exclusive_check = True
    for i in range(num):
        if num_list[i] % (10**len) in check_dict:
            exclusive_check = False
            break
        else:
            check_dict[num_list[i] % (10**len)] = 1
    # print(check_dict)

    if exclusive_check == True:
        print(len)
        break
    else:
        len += 1