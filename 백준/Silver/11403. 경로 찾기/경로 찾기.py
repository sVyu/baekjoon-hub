import os
import copy

n = int(input())
route_list = [list(map(int, input().split())) for _ in range(n)]

# new_route_list = [[0] * n for _ in range(n)]
# new_route_list = [] + route_list
# result_route_list = []

next_route_list = copy.deepcopy(route_list)
prev_route_list = []

while next_route_list != prev_route_list :
    prev_route_list = copy.deepcopy(next_route_list)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if((next_route_list[i][j] * route_list[j][k]) == 1):
                    next_route_list[i][k] = 1
                    # print(i, j, k, next_route_list)
                    # os.system("pause")
    
    # print(prev_route_list)
    # print(next_route_list)
    # print()
# print(next_route_list)
for i in range(n):
    for j in range(n):
        print(next_route_list[i][j], end= ' ')
    print()