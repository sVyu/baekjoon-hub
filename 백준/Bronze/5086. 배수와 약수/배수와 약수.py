result_list = []
while True:
    data_list = list(map(int, input().split()))
    
    if (data_list[0] == 0) & (data_list[1] == 0):
        break
    elif(data_list[1] % data_list[0] == 0):
        result_list.append("factor")
    elif(data_list[0] % data_list[1] == 0):
        result_list.append("multiple")
    else:
        result_list.append("neither")

for i in range(len(result_list)):
    print(result_list[i])