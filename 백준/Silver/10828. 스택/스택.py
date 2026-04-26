import sys
input = sys.stdin.readline

command_num = int(input())
# command_num 만큼의 명령어 입력받음
stack_list = []
for _ in range(command_num):
    command_list = list(map(str, input().split()))
    if(command_list[0] == 'push'):
        stack_list.append(command_list[1])
    elif(command_list[0] == 'pop'):
        if(len(stack_list) == 0): print(-1)
        else: print(stack_list.pop())
    elif(command_list[0] == 'size'):
        print(len(stack_list))
    elif(command_list[0] == 'empty'):
        if(len(stack_list) == 0): print(1)
        else: print(0)
    else: # top
        if(len(stack_list) == 0): print(-1)
        else: print(stack_list[-1])
        
    # print("stack_list : ", stack_list)