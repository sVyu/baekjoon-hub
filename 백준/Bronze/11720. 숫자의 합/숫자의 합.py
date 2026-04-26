list_len = int(input())
int_list = list(map(str, input()))

sum = 0
for i in range(list_len):
    sum += int(int_list[i])

print(sum)