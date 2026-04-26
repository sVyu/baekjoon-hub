str_list = list(input())
for i in range(len(str_list)):
    if 65 <= ord(str_list[i]) < 91: print(chr(ord(str_list[i])+32), end='')
    else: print(chr(ord(str_list[i])-32), end='')