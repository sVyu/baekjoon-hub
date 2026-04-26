str_len = int(input())
str_list = list(input())

p_index = []
for i in range(str_len):
    if(str_list[i] == 'p'): p_index.append(i)
# print(p_index)

count = 0
for i in p_index:
    if((i + 3) >= str_len): break
    elif(str_list[i:i+4] == ['p','P','A','p']):
        count += 1
        str_list[i+3] = 'v' # pPApPAp 일 때 1개만 체크하기 위함
    else: continue
    # print(str_list)
print(count)