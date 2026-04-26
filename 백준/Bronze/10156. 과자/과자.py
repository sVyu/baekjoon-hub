num_list = list(map(int, input().split()))
needed_money = num_list[0]*num_list[1]-num_list[2]

if(needed_money < 0):
    print(0)
else:
    print(needed_money)