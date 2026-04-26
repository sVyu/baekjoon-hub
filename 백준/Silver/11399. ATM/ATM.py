num = int(input())
num_list = list(map(int, input().split()))
num_list.sort()
total_min, certain_index_min = 0, 0

for i in range(len(num_list)):
    certain_index_min += num_list[i]
    total_min += certain_index_min

print(total_min)