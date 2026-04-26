num = int(input())
sum_list = [0] * 2
check = 0
while check < (num*9):
    score_list = list(map(int, input().split()))
    for i in range(2):
        sum_list[i] += score_list[i]

    if( (check+1) % 9 == 0):
        if(sum_list[0] > sum_list[1]):
            print("Yonsei")
        elif(sum_list[0] < sum_list[1]):
            print("Korea")
        else:
            print("Draw")

        sum_list = [0] * 2
    check += 1