str_list = list(input())
for char in str_list:
    alphabet_num = ord(char)

    # upper_case
    if 65 <= ord(char) < 91:
        alphabet_num += 13
        if 91 <= alphabet_num:
            alphabet_num -= 26

    # lower_case
    elif 97 <= ord(char) < 123:
        alphabet_num += 13
        if 123 <= alphabet_num:
            alphabet_num -= 26
    
    print(chr(alphabet_num), end='')