import sys
input = sys.stdin.readline

num = int(input())
num_list = [list(map(int, input().split())) for _ in range(num)]
rate_list = []

for i in range(num):
    count = 1
    for j in range(num):
        if i == j :
            continue
        else:
            if num_list[i][0] < num_list[j][0] and num_list[i][1] < num_list[j][1]:
                count += 1
            else: continue
    rate_list.append(count)

print(*rate_list)