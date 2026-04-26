import sys
input = sys.stdin.readline

N = int(input())
p_list = [0] * N
num_list = list(map(int, input().split()))
num_idx_dict = dict()

for idx in range(N):
    num_idx_dict[idx] = num_list[idx]
# print(num_idx_dict)

new_num_dict = dict(sorted(num_idx_dict.items(), key=lambda x:(x[1], x[0])))
# print(new_num_dict)

val = 0
for idx in new_num_dict.keys():
    p_list[idx] = val
    val += 1

print(*p_list)