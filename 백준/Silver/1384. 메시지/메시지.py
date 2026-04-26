import sys
input = sys.stdin.readline

group_num = 1
while True:
    num = int(input())
    if num == 0 : break

    name_PN_list = [list(map(str, input().split())) for _ in range(num)]
    # print(name_PN_list)
    PN_check = False

    print("Group {0}".format(group_num))
    for name_idx in range(num):
        for PN_idx in range(1, num):
            if name_PN_list[name_idx][PN_idx] == 'N':
                PN_check = True
                target_name_idx = name_idx - PN_idx
                if target_name_idx < 0: target_name_idx += num
                # print(target_name_idx)
                print("{0} was nasty about {1}".format(name_PN_list[target_name_idx][0], name_PN_list[name_idx][0]))
    
    if not PN_check:
        print("Nobody was nasty")
    
    group_num += 1
    print()