case_num = int(input())
case_list = [list(map(int, input().split())) for _ in range(case_num)]
# print(case_list)

for k in range(case_num):
    fibonacci_list = [0, 1]
    i = 1
    while True:
        # i : index (i번째 fibonacci 수)
        i += 1
        fibonacci_list.append((fibonacci_list[i-1]+fibonacci_list[i-2]) % case_list[k][1])
        # print(fibonacci_list)
        if((fibonacci_list[-1] + fibonacci_list[-2]) == 1):
            break

    print(k + 1, i)
    # print(i, fibonacci_list)
