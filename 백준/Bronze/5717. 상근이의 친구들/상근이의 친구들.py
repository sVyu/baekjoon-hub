result_list = []
while True:
    data_list = list(map(int, input().split()))
    if (data_list[0] == 0) & (data_list[1] == 0):
        break
    else:
        result_list.append(data_list[0]+data_list[1])

for i in range(len(result_list)):
    print(result_list[i])