cooking_time = int(input())
hms_list = [0]*3

if cooking_time % 10 != 0:
    print(-1)
    exit()
else:
    if(cooking_time >= 300):
        hms_list[0] = cooking_time // 300
        cooking_time %= 300
    
    if(cooking_time >= 60):
        hms_list[1] = cooking_time // 60
        cooking_time %= 60
    
    hms_list[2] = cooking_time // 10

print("{0} {1} {2}".format(hms_list[0], hms_list[1], hms_list[2]))