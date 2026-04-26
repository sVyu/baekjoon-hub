list_length = int(input())
num_list = list(map(int, input().split()))
dp_list = [1] * list_length
# print(dp_list)

for i in range(1, list_length):
    for j in range(i):
        if((num_list[i] < num_list[j]) & (dp_list[i] == dp_list[j])):
            dp_list[i] += 1
# print(dp_list)
print(max(dp_list))