str_list = list(input())
check_10 = 0
for alphabet in str_list:
    print(alphabet, end='')
    check_10 += 1
    
    if check_10 == 10:
        check_10 = 0
        print()