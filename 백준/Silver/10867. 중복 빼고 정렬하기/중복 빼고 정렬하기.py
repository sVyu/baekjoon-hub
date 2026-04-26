import sys
input = sys.stdin.readline

n = int(input())
num_list = list(map(int, input().split()))
# print(num_list)

# -1000 ~ +1000
check_list = [0]*2001
for num in num_list:
    if check_list[num+1000] == 0: check_list[num+1000] = 1

for i in range(2001):
    if check_list[i] == 1: print(i-1000, end=' ')