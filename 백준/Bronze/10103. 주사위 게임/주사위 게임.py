num = int(input())
dice_list = [list(map(int, input().split())) for _ in range(num)]
score_list = [100] * 2

for i in range(num):
    gab = dice_list[i][0] - dice_list[i][1]
    if gab > 0:
        score_list[1] -= dice_list[i][0]

    elif gab < 0:
        score_list[0] -= dice_list[i][1]

    else:
        continue

print(str(score_list[0])+'\n'+str(score_list[1]))