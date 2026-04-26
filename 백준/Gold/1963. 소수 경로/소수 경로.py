import sys
from queue import deque
input = sys.stdin.readline

def prime_check(num):
    if num == 1: return False
    elif num == 2: return True
    elif num % 2 == 0: return False
    else:
        for div_num in range(3, int(num**(1/2))+1, 2):
            if num % div_num == 0:
                return False
        return True

def bfs(que, prime_check_list, num_check_list, target_num):
    tmp_num, cnt = que.popleft()
    if tmp_num == target_num:
        print(cnt)
        return True
    # print(list(map(int, str(tmp_num))))
    num_list = list(map(int, str(tmp_num)))

    for idx in range(4):
        tmp_num_list = num_list.copy()
        place_value = tmp_num // (10**(3-idx))
        if idx == 0:
            next_num_list = [i for i in range(1, 10) if i != place_value]
        else:
            next_num_list = [i for i in range(10) if i != place_value]
        
        for val in next_num_list:
            tmp_num_list[idx] = val
            # print(tmp_num_list)
            
            next_num = 0
            for i in range(4):
                next_num += tmp_num_list[i] * (10**(3-i))

            if prime_check_list[next_num] and not num_check_list[next_num]:
                num_check_list[next_num] = True
                que.append([next_num, cnt+1])

def solve():
    # 소수 판정, 에라토스테네스의 체 
    prime_check_list = [True] * 10000
    for x in range(2, 10000):
        if prime_check(x):
            for mul_x in range(x*2, 10000, x):
                if prime_check_list[mul_x] == True:
                    prime_check_list[mul_x] = False
        # print(x, prime_check_list[x])

    for _ in range(int(input())):
        start_num, target_num = map(int, input().split())
        num_check_list, found_check = [False] * 10000, False
        que = deque()
        # print(que)

        # 너비 우선 탐색(BFS)
        que.append([start_num, 0])
        while que:
            if bfs(que, prime_check_list, num_check_list, target_num):
                found_check = True
            # print(que)
            # input()
        if not found_check:
            print("Impossible")

solve()