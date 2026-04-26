import sys
input = sys.stdin.readline

for _ in range(int(input())):
    str_list = list(input())
    if 97 <= ord(str_list[0]) < 123:
        str_list[0] = chr(ord(str_list[0])-32)

    print(*str_list, sep='', end='')