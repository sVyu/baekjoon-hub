import sys
input = sys.stdin.readline

n = int(input())
m = int(input())
str_list = list(input().rstrip())
ioi_count_list = [0] * m

ioi_count, o_count = 0, 1000
for idx in range(m):
    if str_list[idx] == 'I':
        # if (0 < idx and str_list[idx-1] == 'I'):
        # not IOI pattern
        if  o_count != 1:
            ioi_count = 0
        # IOI (IO'I') pattern
        else:
            ioi_count += 1
            ioi_count_list[idx] = ioi_count
        o_count = 0
    else: # 'O'
        o_count += 1
#     print(idx, ioi_count, o_count)
# print(ioi_count_list)

sum = 0
for val in ioi_count_list:
    if val >= n:
        sum += 1

print(sum)