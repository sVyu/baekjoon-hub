import sys
input = sys.stdin.readline

num = int(input())
num_list = list(map(int, input().split()))

junwons_power = num_list[0]
survive_check = True

sorted_power_list = sorted(num_list[1:])
# print(sorted_power_list)

# 준원이 제외 1명 이상이면
if(num >= 2):
    for i in range(0, num-1):
        if(junwons_power > sorted_power_list[i]): junwons_power += sorted_power_list[i]
        else:
            survive_check = False
            break    
        # print(junwons_power)

# print(survive_check)
if(survive_check): print("Yes")
else: print("No")