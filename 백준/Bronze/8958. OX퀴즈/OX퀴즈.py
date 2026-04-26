num = int(input())
score_list = []
for i in range(num):
    o_score = 0
    ones_score_sum = 0
    
    ans_list = list(str(input()))
    for j in range(len(ans_list)):
        if(ans_list[j] == 'O'):
            o_score += 1
            ones_score_sum += o_score
        else:           # 'X'
            o_score = 0
    score_list.append(ones_score_sum)

for i in range(num):
    print(score_list[i])