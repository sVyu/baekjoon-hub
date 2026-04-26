import sys
input = sys.stdin.readline

scenario_num = 1
while True:
    K = int(input())
    if K == 0: break
    else:
        name_list = [input().rstrip() for _ in range(K)]
        # print(name_list)
        
        check_list = [True] * K
        for _ in range(2*K-1):
            num, check = map(str, input().split())
            num = int(num)
            if check_list[num-1] == True: check_list[num-1] = False
            else: check_list[num-1] = True
        # print(check_list)

        for idx in range(K):
            if check_list[idx] == False:
                print(scenario_num, name_list[idx])
                break
    
    scenario_num += 1