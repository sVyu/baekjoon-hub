num_list = list(map(int, input()))
# print(num_list)
check_list = [0] * 9 # 0 ~ 8

for i in range(len(num_list)):
    if num_list[i] == 9:
        check_list[6] += 1
    else:
        check_list[num_list[i]] += 1

if check_list[6] % 2 == 1: check_list[6] += 1
check_list[6] //= 2

print(max(check_list))