import sys
input = sys.stdin.readline

n, k = map(int, input().split())
str_list = ['?'] * n
alpha_list = [-1] * 26
index = 0
normal_check = True

for _ in range(k):
    s, letter = map(str, input().split())
    s = int(s)
    index = (index + s) % n
    
    # 현재 index의 글자가 '?'이 아니면서 입력받은 글자와 다른 경우 (1인덱스 2글자)
    if(str_list[index] != '?') & (str_list[index] != letter): 
        normal_check = False
        break
    # 하나의 글자가 두 개 이상의 index에서 나타나는 경우 (1글자 2인덱스)
    elif(alpha_list[(ord(letter)-65)] != -1) and (alpha_list[(ord(letter)-65)] != index):
        normal_check = False
        break
    else: str_list[index] = letter
    alpha_list[ord(letter)-65] = index

if(normal_check == True):
    # for i in range(index, -1, -1): print(str_list[i], end='')
    # for i in range(n-1, index, -1): print(str_list[i], end='')
    for i in range(n, 0, -1):
        print(str_list[(i+index)%n], end = '')
else: print("!")