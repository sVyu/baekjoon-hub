import sys
m, n = map(int, input().split())
checkboard_list = [list(sys.stdin.readline().rstrip()) for _ in range(m)]
# print(checkboard_list)

# m, n은 각각 8이상이므로 check 필요 X
# i, j : 시작돌 위치
# 바꿔야 하는 돌의 최대 개수는 64개이므로 min을 64로 설정
min_count = 64
for i in range(m-7):
    for j in range(n-7):
        count = 0
        go_stone = {0:'W', 1:'B'}
        for x in range(0, 8):
            for y in range(0, 8):
                # 시작 돌이 White
                if(checkboard_list[i+x][j+y] == go_stone[(x+y)%2]): count += 0
                else: count += 1
        # print(i, j, count, 'W')
        if(count < min_count): min_count = count

        count = 0
        for x in range(8):
            for y in range(8):
                # 시작 돌이 Black
                if(checkboard_list[i+x][j+y] == go_stone[(x+y+1)%2]): count += 0
                else: count += 1
        # print(i, j, count, 'B')
        if(count < min_count): min_count = count

print(min_count)