import sys

def solve():
    num = int(sys.stdin.readline())
    num_list = [i for i in range(1, (num//2)+2)]
    # print(num_list)

    cnt = 0
    if(num >= 3):
        first_index = 0
        second_index = 1
        len_num_list = len(num_list)
        while True:
            list_sum = sum(num_list[first_index:second_index+1])
            if(list_sum < num):
                if(second_index < (len_num_list-1)): second_index += 1
                else: break
            elif(list_sum > num) :
                if(first_index < (len_num_list-1)): first_index += 1
                else: break
            else: # 조건에 부합하는 경우, 원하는 sum 원소들을 찾은 경우
                cnt += 1
                # print(num_list[first_index:second_index+1])
                if(second_index == (len_num_list-1)): break
                else: second_index += 1
            # print(first_index, second_index)
    # 해당 숫자 그대로인 숫자도 포함해서 +1 (ex. 15면 15)
    print(cnt+1)
solve()