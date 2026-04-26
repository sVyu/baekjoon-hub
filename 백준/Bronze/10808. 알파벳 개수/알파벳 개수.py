str_list = list(input())
alphabet_list = [0] * 26

for alphabet in str_list:
    alphabet_list[ord(alphabet)-97] += 1

print(*alphabet_list)