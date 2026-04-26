num = int(input())
point_list = [list(map(int,input().split())) for _ in range(num)]
# result_list = [0]*5     # index : Q1, Q2, Q3, Q4, AXIS
result_list = [0 for _ in range(5)]

for i in range(num):
    if(point_list[i][1] > 0):
        if(point_list[i][0] > 0):
            result_list[0] += 1     # 1사분면
        elif(point_list[i][0] < 0):
            result_list[1] += 1     # 2사분면
        else:
            result_list[4] += 1     # AXIS

    elif(point_list[i][1] < 0):
        if(point_list[i][0] < 0):
            result_list[2] +=1      # 3사분면
        elif(point_list[i][0] > 0):
            result_list[3] += 1     # 4사분면
        else:
            result_list[4] += 1     # AXIS

    else:
        result_list[4] += 1         # AXIS

for i in range(5):
    if(i == 4):
        print("AXIS: {0}".format(result_list[i]))
    else:
        print("Q{0}: {1}".format((i+1), result_list[i]))