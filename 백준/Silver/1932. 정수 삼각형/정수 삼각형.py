triangle_height = int(input())
num_list = [list(map(int, input().split())) for _ in range(triangle_height)]
# print(num_list)
sum_list = [[0] * triangle_height for _ in range(triangle_height)]
# print(sum_list)

for i in range(triangle_height):
    if(i == 0):
        sum_list[0][0] = num_list[0][0]
    elif(i == 1):
        sum_list[1][0] = sum_list[0][0] + num_list[1][0]
        sum_list[1][1] = sum_list[0][0] + num_list[1][1]
    else:
        for j in range(i+1):
            if(j == 0):
                sum_list[i][0] = sum_list[i-1][0] + num_list[i][0]
            elif(j == i):
                sum_list[i][j] = sum_list[i-1][j-1] + num_list[i][j]
            else:
                max_sum = [sum_list[i-1][j-1], sum_list[i-1][j]]
                sum_list[i][j] = max(max_sum) + num_list[i][j]

# for i in range(triangle_height):
#     print(i, sum_list[i])

print(max(sum_list[triangle_height-1]))