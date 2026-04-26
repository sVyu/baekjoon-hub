import sys

def cal_sum(num_list):
    sum = 0
    time = 0
    for i in range(11):
        time += num_list[i][0]
        sum += time + num_list[i][1]*20
    return sum

num_list = sorted([list(map(int, input().split())) for _ in range(11)], key=lambda x:x[0])
# print(num_list)
print(cal_sum(num_list))