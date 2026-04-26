import itertools

val_l, val_c = map(int, input().split())
chr_list = sorted(list(input().split()))
vowles_list = ['a', 'e', 'i', 'o', 'u']
# print(chr_list)

# for ans_str in itertools.permutations(chr_list, val_l):
for ans_str in itertools.combinations(chr_list, val_l):
    # print(*ans_str)
    vowles_num, consonants_num = 0, 0

    for one_chr in ans_str:
        if one_chr in vowles_list: vowles_num += 1
        else: consonants_num += 1
    
    if vowles_num >= 1 and consonants_num >= 2:
        # print(ans_str, vowles_num, consonant_num)
        print(*ans_str, sep='')