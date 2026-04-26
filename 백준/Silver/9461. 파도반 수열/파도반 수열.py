import sys
input = sys.stdin.readline

dp_list = [0]*101
dp_list[1:6] = [1,1,1,2,2]
for i in range(6, 101):
    dp_list[i] = dp_list[i-1] + dp_list[i-5]
# print(dp_list)

for _ in range(int(input())):
    print(dp_list[int(input())])