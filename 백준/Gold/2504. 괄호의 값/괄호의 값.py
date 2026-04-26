import sys

def solve():
    bracket_list = list(sys.stdin.readline().rstrip())
    # print(bracket_list)

    mul_num = 1
    sum = 0
    stack_list = []

    for i in range(len(bracket_list)):
        if bracket_list[i] == '(' :
            mul_num *= 2
            stack_list.append('(')
        elif bracket_list[i] == '[' :
            mul_num *= 3
            stack_list.append('[')
        elif bracket_list[i] == ')' :
            if not stack_list or stack_list.pop() != '(':
                sum = 0
                break
            else:
                mul_num //= 2
                if bracket_list[i-1] == '(': sum += mul_num * 2
        elif bracket_list[i] == ']' :
            if not stack_list or stack_list.pop() != '[':
                sum = 0
                break
            else:
                mul_num //= 3
                if bracket_list[i-1] == '[': sum += mul_num * 3
        # print(i, mul_num, stack_list, sum)
    if stack_list: print(0)
    else: print(sum)

solve()