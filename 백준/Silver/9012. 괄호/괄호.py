import sys
input = sys.stdin.readline

num = int(input())
for _ in range(num):
    line = list(input().rstrip())
    # print(line)
    stack_list = []

    YES_check = True
    for i in range(len(line)):
        if(line[i] == '('): stack_list.append(line[i])
        elif(line[i] == ')'):
            if(len(stack_list) == 0):
                YES_check = False
                break
            else: stack_list.pop()
        # print(i, stack_list)

    if((len(stack_list) == 0) & YES_check): print("YES")
    else: print("NO")