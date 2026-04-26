num_list = list(map(int, input()))
count = 0

while len(num_list) > 1:
    num_list = list(map(int, str(sum(num_list))))
    # print(num_list)
    count += 1

print(count, 'YES' if num_list[0] % 3 == 0 else 'NO', sep = '\n')