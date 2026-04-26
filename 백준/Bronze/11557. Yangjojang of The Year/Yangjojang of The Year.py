num_of_test_case = int(input())
winner_list = []

for i in range(num_of_test_case):
    num_of_col = int(input())
    col_list = [input().split() for _ in range(num_of_col)]

    winner = col_list[0][0]
    for j in range(len(col_list)-1):
        if(int(col_list[j][1]) < int(col_list[j+1][1])):
            winner = col_list[j+1][0]

    # print(winner)
    winner_list.append(winner)

for i in range(len(winner_list)):
    print(winner_list[i])