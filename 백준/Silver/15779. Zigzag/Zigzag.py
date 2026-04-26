import sys
input = sys.stdin.readline

num = int(input())
num_list = list(map(int, input().split()))
gap_list = [0] * (num-1)
zigzag_list = [2] * (num-1)

for i in range(num-1):
    gap_list[i] = num_list[i+1] - num_list[i]
# print(num_list)
# print(gap_list)

zigzag_count = 0
for i in range(1, num-1):
    if gap_list[i] > 0:
        if gap_list[i-1] < 0: zigzag_count += 1
        else: zigzag_count = 0
    elif gap_list[i] < 0:
        if gap_list[i-1] > 0: zigzag_count += 1
        else: zigzag_count = 0
    else: zigzag_count = 0
    zigzag_list[i] += zigzag_count

# print(zigzag_list)
print(max(zigzag_list))