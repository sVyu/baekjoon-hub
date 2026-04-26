import sys
input = sys.stdin.readline

def solve():
    list_a = list(input().rstrip())
    boom_str = list(input().rstrip())
    stack_list = []
    # print(list_a, boom_str)
    len_boom_str = len(boom_str)

    for i in range(len(list_a)):
        stack_list.append(list_a[i])

        if len(stack_list) >= len_boom_str:
            # print(stack_list[-len_boom_str:])
            if stack_list[-len_boom_str:] == boom_str:
                # stack_list = stack_list[:-len_boom_str]
                for _ in range(len_boom_str):
                    stack_list.pop()

    if stack_list: print(''.join(stack_list))
    else: print("FRULA")

solve()