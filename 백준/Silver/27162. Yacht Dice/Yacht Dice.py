import itertools
from collections import defaultdict

word = ['_'] + list(input())
# print(word)
fixed_dices = list(map(int, input().split()))
dices_dict = defaultdict(int)
for dice in fixed_dices:
    dices_dict[dice] += 1
# print(dices_dict)
max_ans = 0

for new_dices in itertools.combinations_with_replacement(range(1, 7), 2):
    # print(new_dices)
    tmp_dices_dict = dices_dict.copy()

    for dice in new_dices:
        tmp_dices_dict[dice] += 1
    # print(tmp_dices_dict)
    
    ans = 0
    # 1 ~ 6
    for i in range(1, 7):
        if word[i] == 'Y':
            ans = max(ans, i*tmp_dices_dict[i])
    
    # 7 - Four of a Kind
    if word[7] == 'Y':
        for i in range(1, 7):
            if tmp_dices_dict[i] >= 4:
                ans = max(ans, 4*i)
    
    # 8 - Full House
    if word[8] == 'Y':
        triple_check, double_check = False, False
        triple_num, double_num = -1, -1
        for i in range(1, 7):
            if tmp_dices_dict[i] == 3:
                triple_check = True
                triple_num = i
            elif tmp_dices_dict[i] == 2:
                double_check = True
                double_num = i
        
        if triple_check and double_check:
            ans = max(ans, 3*triple_num + 2*double_num)
    
    # 9, 10:
    if tmp_dices_dict[2] == 1 and tmp_dices_dict[3] == 1 and\
        tmp_dices_dict[4] == 1 and tmp_dices_dict[5] == 1:
        if word[9] == 'Y' and tmp_dices_dict[1] == 1:
            ans = max(ans, 30)
        if word[10] == 'Y' and tmp_dices_dict[6] == 1:
            ans = max(ans, 30)
    
    # 11
    if word[11] == 'Y':
        for i in range(1, 7):
            if tmp_dices_dict[i] == 5:
                ans = max(ans, 50)

    # 12
    if word[12] == 'Y':
        # ans = max(ans, sum(tmp_dices_dict.values()))
        sum_of_vals = 0
        for key, val in tmp_dices_dict.items():
            sum_of_vals += key*val
        ans = max(ans, sum_of_vals)
    
    max_ans = max(max_ans, ans)

print(max_ans)