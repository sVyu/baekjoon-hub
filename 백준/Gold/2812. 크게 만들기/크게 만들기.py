import sys
input = sys.stdin.readline

def solve():
    n, k = map(int, input().split())
    num_list = list(map(int, input().rstrip()))
    # print(num_list)
    num_stack = []

    for i in range(n):
        if k > 0 : # 아직 지울 수 있다면
            if(not num_stack):
                num_stack.append(num_list[i])
            else:
                # 기존 num_stack의 마지막 수보다 num_list[i]가 클 때 k가 0보다 크다면 pop()
                while num_stack and k > 0:
                    if num_stack[-1] < num_list[i] :
                        num_stack.pop()
                        k -= 1
                    else: # num_stack[-1] >= num_list[i]
                        break
                num_stack.append(num_list[i])
        else: # k == 0, 더 이상 지울 수 없음
            num_stack.append(num_list[i])

    # k가 남아있는 경우도 계산해야 함, 예를 들면 내림차순의 형태를 띄는 수
    # print(k, num_stack)
    if k > 0: num_stack = num_stack[:-k]
    return num_stack

for i in solve():
    print(i, end='')