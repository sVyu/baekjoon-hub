import sys
str_list = list(sys.stdin.readline().rstrip())

len_str_list = len(str_list)
index = 0
pos_check = True

while True:
    # pi ka chu 로 index를 len_str_list까지 채웠다면 True / break
    if(index == len_str_list): break
    elif (len_str_list - index) >= 3 and str_list[index:index+3] == ['c','h','u']:
        index += 3
    elif (len_str_list - index) >= 2 and str_list[index:index+2] == ['p','i']:
        index += 2
    elif (len_str_list - index) >= 2 and str_list[index:index+2] == ['k','a']:
        index += 2
    # pi ka chu 로 발음할 수 없는 문자열이면 False / break
    else:
        pos_check = False
        break

if(pos_check): print("YES")
else: print("NO")
