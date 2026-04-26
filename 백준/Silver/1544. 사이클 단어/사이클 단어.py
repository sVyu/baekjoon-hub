import sys
input = sys.stdin.readline

word_dict = dict()
for i in range(int(input())):
    word_list = list(input().rstrip())
    overlapped_word_check = False
    
    for start_idx in range(len(word_list)):
        # this code is not work - new_list : None
        # new_list = word_list[start_idx:].append(word_list[:start_idx])

        # be write like below code
        new_list = word_list[start_idx:]
        new_list.extend(word_list[:start_idx])
        # print(new_list)
        
        tupled_new_list = tuple(new_list)
        # print(tupled_new_list)
        if tupled_new_list in word_dict:
            word_dict[tupled_new_list] += 1
            overlapped_word_check = True
            # print(new_list, "haha !")

    if overlapped_word_check == False:
        word_dict[tuple(word_list)] = 1

print(len(word_dict))