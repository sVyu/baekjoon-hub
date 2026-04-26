num = int(input())
num_list = [list(str(input())) for _ in range(num)]
value_list = [0] * 26

for i in range(num):
    value = 1
    for j in range(len(num_list[i])-1, -1, -1):
        value_list[(ord(num_list[i][j]))-65] += value   # A : 65
        value *= 10

sum = 0
value_list.sort(reverse=True)
for i in range(10):
    if(value_list[i] == 0): break 
    else: sum += value_list[i] * (9 - i)

print(sum)