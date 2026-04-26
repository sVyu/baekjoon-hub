import sys
input = sys.stdin.readline

num = int(input())
num_list = [int(input()) for _ in range(num)]

comp_num = max(num_list)
count = num

for i in range(num-1, -1, -1):
    if(num_list[i] == comp_num):
        count -= 1
        comp_num -= 1

print(count)