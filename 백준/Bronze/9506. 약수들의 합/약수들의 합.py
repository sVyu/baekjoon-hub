num_list = []
while True:
    num = int(input())
    if(num == -1):
        break
    num_list.append(num)

def check_perfect_number(num):
    div_list = [1]
    div = 1
    while True:
        div += 1
        if (num % div == 0) & (num != div):
            div_list.append(div)
        elif num <= div :
            break
        else:
            continue
    
    if(num == sum(div_list)):
        print("{0} = ".format(num), end='')
        for i in range(len(div_list)-1):
            print("{0} + ".format(div_list[i]), end='')
        print(div_list[-1])
    else:
        print("{0} is NOT perfect.".format(num))

for i in range(len(num_list)):
    check_perfect_number(num_list[i])