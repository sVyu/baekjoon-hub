num = int(input())
command_list = [list(str(input())) for _ in range(num)]
result_command_list = command_list[0]

for i in range(1, len(command_list)):
    for j in range(0, len(command_list[i])):
        if(command_list[i][j] != command_list[i-1][j]):
            result_command_list[j] = '?'

for i in range(len(result_command_list)):
    print(result_command_list[i], end='')