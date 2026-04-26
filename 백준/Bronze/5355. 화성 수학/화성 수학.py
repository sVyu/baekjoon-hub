num = int(input())
exp_list = []
row_check = 0

while row_check < num:
    exp_list.append(input().split())
    row_check += 1

row_check = 0
ans = 0

while row_check < num:
    col_check = 1
    ans = float(exp_list[row_check][0])

    while col_check < len(exp_list[row_check]):
        if exp_list[row_check][col_check] == '@':
            ans *= 3
        elif exp_list[row_check][col_check] == '%':
            ans += 5
        elif exp_list[row_check][col_check] == '#':
            ans -= 7
        else:
            print("error\n")
        
        col_check += 1

    print("{0:.2f}".format(ans))
    row_check += 1