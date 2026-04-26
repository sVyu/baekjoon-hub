import math
import sys

input_value = sys.stdin.readline().rstrip()
num_list = list(map(int, input_value))
list_len = len(num_list)
new_num_list = [0] * list_len

# # 2의 배수나 5의 배수인지 혹은 3의 배수인지 check
# def multiple_check(list):
#     if( ((list[-1]%2) == 0) | (list[-1] == 5) | (sum(list) % 3 == 0)):
#         print("no")
#         # quit()
#         sys.exit(0)

# 소수 체크 함수
def prime_num_check(num):
    if num == 1: return False
    elif num == 2: return True
    elif num % 2 == 0: return False # 2가 아닌 2의 배수

    # 3부터 루트(num)까지 check
    prime_check = True
    for i in range(3, int(math.sqrt(num))+1, 2):
        if(num % i == 0):
            prime_check = False
            break

    return(prime_check)

# list를 숫자로 만드는 함수
def list_to_num(list):
    num = 0
    multiple_value = 1
    for i in range(list_len-1, -1, -1):
        num += list[i] * multiple_value
        multiple_value *= 10
    return num

# multiple_check(num_list)
# 3, 4, 7은 (뒤집으면, 180도 돌리면) 숫자가 아니다, 확인하면서 숫자 돌림(new_num_list)
for i in range(list_len):
    if((num_list[i] == 3) | (num_list[i] == 4) | (num_list[i] == 7)):
        print("no")
        # quit()
        sys.exit(0)
    elif(num_list[i] == 6): new_num_list[list_len-1-i] = 9
    elif(num_list[i] == 9): new_num_list[list_len-1-i] = 6
    else: new_num_list[list_len-1-i] = num_list[i]
# print(num_list)
# print(new_num_list)
# multiple_check(new_num_list)

new_value = list_to_num(new_num_list)

# 뒤집어진(new) 숫자와 기존 숫자를 체크해서 둘 다 소수면 yes 아니면 no 
# print(input_value, new_value)
if(prime_num_check(new_value) & prime_num_check(int(input_value))): print("yes")
# if(prime_num_check(new_value)): print("yes")
else: print("no")