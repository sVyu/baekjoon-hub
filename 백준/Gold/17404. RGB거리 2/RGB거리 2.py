import sys
input = sys.stdin.readline

N = int(input())
val_list = [list(map(int, input().split())) for _ in range(N)]
# print(dp_list)
val_min = 1000000

for z in range(3):
    dp_list = [[1000000]*3 for _ in range(N)]
    dp_list[0] = val_list[0]
    for x in range(3):
        if z != x:
            dp_list[1][x] = dp_list[0][z] + val_list[1][x]
    # print(dp_list)
    
    for y in range(2, N-1):
        for x in range(3):
            for comp_x in range(3):
                if x != comp_x:
                    if dp_list[y][x] > dp_list[y-1][comp_x]:
                        dp_list[y][x] = dp_list[y-1][comp_x]
            dp_list[y][x] += val_list[y][x]
    
    for x in range(3):
        if z != x:
            for comp_x in range(3):
                if x != comp_x:
                    if dp_list[N-1][x] > dp_list[N-2][comp_x]:
                        dp_list[N-1][x] = dp_list[N-2][comp_x]
            dp_list[N-1][x] += val_list[N-1][x]
    # print(dp_list)

    val_min = min(val_min, min(dp_list[N-1]))
    # print(val_min)

print(val_min)