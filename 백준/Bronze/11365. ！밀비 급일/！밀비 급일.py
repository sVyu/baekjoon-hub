import sys
input = sys.stdin.readline

while True:
    str_list = input().rstrip()
    if str_list == 'END': break
    else: str_list = list(str_list)
    
    print(*str_list[::-1], sep='')