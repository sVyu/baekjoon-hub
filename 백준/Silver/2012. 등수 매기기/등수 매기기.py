import sys

num = int(input())
num_list = [int(sys.stdin.readline()) for _ in range(num)]
num_list.sort()
# print(num_list)

unsatisfied_point = 0
for i in range(len(num_list)):
    unsatisfied_point += abs((i+1) - num_list[i])

print(unsatisfied_point)