import sys
input = sys.stdin.readline

col_num, row_num = map(int, input().split())
row_cut_list, col_cut_list = [], []
for _ in range(int(input())):
    check_row_or_col, line_num = map(int, input().split())
    if check_row_or_col == 0:
        row_cut_list.append(line_num)
    else:
        col_cut_list.append(line_num)

row_cut_list.append(row_num)
col_cut_list.append(col_num)

row_cut_list.sort()
col_cut_list.sort()

# print(row_cut_list, col_cut_list)

pre_val = 0
max_row, max_col = 0, 0

for row_val in row_cut_list:
    if max_row < row_val - pre_val:
        max_row = row_val - pre_val
    pre_val = row_val
    # print(row_val, pre_val, max_row)
pre_val = 0
for col_val in col_cut_list:
    if max_col < col_val - pre_val:
        max_col = col_val - pre_val
    pre_val = col_val
    # print(col_val, pre_val, max_col)

print(max_row * max_col)