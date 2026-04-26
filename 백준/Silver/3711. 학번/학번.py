import sys
input = sys.stdin.readline

for _ in range(int(input())):
    g = int(input())
    g_list = [int(input()) for _ in range(g)]

    div_num = 1
    while True:
        mod_set = set()
        min_ans_check = True

        for idx in range(g):
            if (g_list[idx] % div_num) not in mod_set:
                mod_set.add(g_list[idx] % div_num)
            else:
                min_ans_check = False
            # print(idx, div_num, mod_val_list[:10])

        if min_ans_check: break
        else: div_num +=1
    print(div_num)