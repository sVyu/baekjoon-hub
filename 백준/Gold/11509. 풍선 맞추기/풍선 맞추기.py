import sys

num = int(sys.stdin.readline())
num_list = list(map(int, sys.stdin.readline().split()))
num_list.insert(0, 0)

# 0부터 n까지, index 편의를 위해 크기 1만큼 더 크게 초기화
arrow_list = [0] * (max(num_list) + 1)
arrow_count = 0
for i in range(1, num + 1):
    if(arrow_list[num_list[i]] == 0):
        arrow_list[num_list[i] - 1] += 1
        arrow_count += 1
    else:
        arrow_list[num_list[i]] -= 1
        arrow_list[num_list[i]-1] += 1
    # print(arrow_list)

print(arrow_count)