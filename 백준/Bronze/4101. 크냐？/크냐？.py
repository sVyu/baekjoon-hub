num_list = []
count = 0

while True:
    num_list.append(list(map(int, input().split())))
    if (num_list[count][0] == 0) & (num_list[count][1] == 0):
        del num_list[count]
        break
    count += 1

for i in range(len(num_list)):
    if(num_list[i][0] > num_list[i][1]):
        print("Yes")
    else:
        print("No")