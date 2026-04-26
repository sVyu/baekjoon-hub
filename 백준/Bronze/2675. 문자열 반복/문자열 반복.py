line_num = int(input())

s_list = [input().split() for _ in range(line_num)]

for num in range(len(s_list)):
    out_array = list(s_list[num][1])

    for num2 in range(len(out_array)):
        for k in range(int(s_list[num][0])):
            print(out_array[num2], end='')

    print()