import sys

n, m = map(int, sys.stdin.readline().rstrip().split())
pizza_boxes = [list(map(int, sys.stdin.readline().rstrip().split())) for _ in range(n)]
# print(pizza_boxes)
check_pizza_list = [[0] * m  for _ in range(n)]

# 각 행의 최대 boxes 좌표 check
for i in range(0, n):
    max_index = 0
    for j in range(1, m):
        if(pizza_boxes[i][j] > pizza_boxes[i][max_index]): max_index = j
    check_pizza_list[i][max_index] = 1

# 각 열의 최대 boxes 좌표 check
for j in range(0, m):
    max_index = 0
    for i in range(1, n):
        if(pizza_boxes[i][j] > pizza_boxes[max_index][j]): max_index = i
    check_pizza_list[max_index][j] = 1

# pizza 합계 계산
sum = 0
for i in range(n):
    for j in range(m):
        # if ([i, j] not in max_index_list): sum += pizza_boxes[i][j]
        if(check_pizza_list[i][j] == 0): sum += pizza_boxes[i][j]

# print(max_index_list)
print(sum)