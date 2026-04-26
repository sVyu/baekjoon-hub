n, k  = map(int, input().split())
num_list = list(map(int, input().split()))

gap_list = []
for i in range(n-1):
    gap_list.append([(num_list[i+1] - num_list[i]), i+1])
# print(gap_list)
gap_list.sort(key = lambda x:(-x[0]))
# print(gap_list)

top_gap_index_list = []
for i in gap_list[:k-1]:
    # print(gap_list[i])
    top_gap_index_list.append(i[1])
# print(top_gap_index_list)
top_gap_index_list.sort()
# print(top_gap_index_list)

total_sum = 0
sum_start_index, sum_end_index = 0, 0

for i in top_gap_index_list:
    # print(i)
    sum_end_index = i
    total_sum += (num_list[sum_end_index-1] - num_list[sum_start_index])
    sum_start_index = sum_end_index

if(sum_end_index != (n-1)):
    total_sum += num_list[-1] - num_list[sum_end_index]

print(total_sum)