import sys
input = sys.stdin.readline
num = int(input())
num_list = []

for _ in range(num):
    plus_num = int(input())
    if(plus_num) == 0: num_list.pop()
    else: num_list.append(plus_num)

print(sum(num_list))