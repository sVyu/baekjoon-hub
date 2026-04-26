row_num = int(input())
num_list = []
check = 0

while check < row_num:
    num_list.append([])
    a, b = map(int, input().split())
    num_list[check].extend([a, b])
    check += 1

check = 0
while check < row_num:
    print("Case #{0}: {1} + {2} = {3}" .format(check+1, num_list[check][0], \
            num_list[check][1], num_list[check][0]+num_list[check][1]))
    check += 1