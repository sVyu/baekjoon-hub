import sys

k, list_len = map(int, sys.stdin.readline().rstrip().split())
number_list = [sys.stdin.readline().rstrip() for _ in range(list_len)]
# print(k, list_len, number_list)

# dictionary에 하나씩 입력
register_dict = {}
for i in range(list_len):
    register_dict[number_list[i]] = i
# print(register_dict)

# 등록 dictionary 의 key, value 거꾸로
register_dict = dict(map(reversed, register_dict.items()))
# print(register_dict)

# 0부터 시작해서 k명 만큼 수강 신청 → print
count = 0
for i in range(list_len):
    if(i in register_dict):
        print(register_dict[i])
        count += 1
    else: continue
    if(count == k): break