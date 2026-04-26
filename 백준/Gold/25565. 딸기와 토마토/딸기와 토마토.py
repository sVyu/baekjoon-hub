import sys
input = sys.stdin.readline

n, m, k = map(int, input().split())
graph = [list(map(int, input().split())) for _ in range(n)]
# print(graph)
pos_point_list, ans_list = [], []

# col
for y in range(n-k+1):
    for x in range(m):
        pos_check = True
        for plus_y in range(k):
            if graph[y+plus_y][x] != 1:
                pos_check = False
                break
        # print(y, x, pos_check)
        if pos_check:
            pos_point_list.append([y, x, 0])

# row
for y in range(n):
    for x in range(m-k+1):
        pos_check = True
        for plus_x in range(k):
            if graph[y][x+plus_x] != 1:
                pos_check = False
                break
        if pos_check:
            pos_point_list.append([y, x, 1])
# print(pos_point_list)

if len(pos_point_list) == 1:
    start_y, start_x, direction = pos_point_list[0][0], pos_point_list[0][1], pos_point_list[0][2]
    # print(start_y, start_x, direction)

    if direction == 0:
        for plus_val in range(k):
            ans_list.append([start_y+plus_val, start_x])
    else:
        for plus_val in range(k):
            ans_list.append([start_y, start_x+plus_val])
    # print(ans_list)
else:
    for i in range(2):
        start_y, start_x, direction = pos_point_list[i][0], pos_point_list[i][1], pos_point_list[i][2]
    
        if direction == 0:
            for plus_val in range(k):
                graph[start_y+plus_val][start_x] += 1
        else:
            for plus_val in range(k):
                graph[start_y][start_x+plus_val] += 1
    # print(graph)

    for y in range(n):
        for x in range(m):
            if graph[y][x] == 3:
                ans_list.append([y, x])

# print(ans_list)
ans_list = sorted(ans_list, key=lambda x:(x[0],x[1]))
if len(ans_list) == 0: print(0)
else:
    print(len(ans_list))
    for x, y in ans_list:
        print(x+1, y+1)