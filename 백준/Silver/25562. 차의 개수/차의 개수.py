num = int(input())

max_list, min_list = [1], [i for i in range(1, num+1)]
max_set, min_set = set(), set()
tmp_num, plus_num = 1, 30

for _ in range(num-1):
    tmp_num += plus_num
    max_list.append(tmp_num)
    plus_num += 31
    # plus_num *= 7
# print(max_list)
# print(min_list)

for num_one in range(0, num-1):
    for num_two in range(num_one+1, num):
        if abs(max_list[num_two] - max_list[num_one]) not in max_set:
            max_set.add(abs(max_list[num_two] - max_list[num_one]))
        if abs(min_list[num_two] - min_list[num_one]) not in min_set:
            min_set.add(abs(min_list[num_two] - min_list[num_one]))
# print(len(max_set), max_set)
# print(len(min_set), min_set)

print(len(max_set))
print(*max_list, sep=' ')
print(len(min_set))
print(*min_list, sep=' ')