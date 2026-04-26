num = int(input())
num_list = [list(map(int, input().split())) for _ in range(num)]
ad_str_list = []

for i in range(len(num_list)):
    benefit = (num_list[i][1] - num_list[i][0] - num_list[i][2])
    if benefit > 0:
        print("advertise")
    elif benefit == 0:
        print("does not matter")
    else:
        print("do not advertise")