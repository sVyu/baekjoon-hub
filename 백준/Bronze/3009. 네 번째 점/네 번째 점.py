num_list = [list(map(int, input().split())) for _ in range(3)]
ans_list =[]

for i in range(2):
    if num_list[0][i] == num_list[1][i]:
        ans_list.append(num_list[2][i])

    elif num_list[0][i] == num_list[2][i]:
        ans_list.append(num_list[1][i])
    
    else:
        ans_list.append(num_list[0][i])

print(ans_list[0], ans_list[1])