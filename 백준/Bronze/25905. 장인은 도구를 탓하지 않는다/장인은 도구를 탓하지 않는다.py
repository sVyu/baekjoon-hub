import sys
input = sys.stdin.readline

def factorial(num):
    return_val = 1
    for mul_num in range(2, num+1):
        return_val *= mul_num
    return return_val

p_list = sorted([float(input()) for _ in range(10)], reverse=True)
# print(p_list)

ans = 1
for p in p_list[:-1]:
    ans *= p

print((ans/factorial(9))*(10**9))