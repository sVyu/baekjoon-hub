str_list = list(input())
alphabet_list = [-1] * 26
for i in range(len(str_list)):
    if alphabet_list[ord(str_list[i])-97] == -1:
        alphabet_list[ord(str_list[i])-97] = i

print(*alphabet_list)