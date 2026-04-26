import sys
input = sys.stdin.readline

sum_odd_num, min_odd_num = 0, 100
for _ in range(7):
    num = int(input())
    if num % 2 == 1:
        sum_odd_num += num
        if min_odd_num > num : min_odd_num = num

if min_odd_num == 100: print(-1)
else: print(sum_odd_num, min_odd_num, sep = '\n')