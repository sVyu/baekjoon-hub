num = int(input())
num_list = [list(map(int, input().split())) for _ in range(num)]
reward_list = []

for i in range(num):
    num_list[i].sort()
    if (num_list[i][0] == num_list[i][1]) & (num_list[i][1] == num_list[i][2]):
        reward_list.append(10000 + num_list[i][0] * 1000)
    elif (num_list[i][0] == num_list[i][1]) | (num_list[i][1] == num_list[i][2]):
        reward_list.append(1000 + num_list[i][1] * 100)
    else:
        reward_list.append(num_list[i][2]*100)

reward_list.sort()
print(reward_list[-1])