import sys
input = sys.stdin.readline

n = int(input())
n_list = list(map(int, input().split()))
add_num, sum = 0, 0

for i in n_list:
    if i == 1:
        add_num += 1
        sum += add_num
    else: add_num = 0

print(sum)