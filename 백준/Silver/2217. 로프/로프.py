import sys
input = sys.stdin.readline

num = int(input())
rope_list = sorted([int(input()) for _ in range(num)])
# print(rope_list)

# sum_of_weights = sum(rope_list)
num_of_ropes = len(rope_list)
max_wk = 0

for rope in rope_list:
    tmp_wk = rope * num_of_ropes
    if max_wk < tmp_wk:
        max_wk = tmp_wk
    num_of_ropes -= 1
    # print(max_wk, tmp_wk)

print(max_wk)
