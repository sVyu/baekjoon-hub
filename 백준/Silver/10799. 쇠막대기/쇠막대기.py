def solve():
    pipe_list = list(input())
    # print(pipe_list)
    pipe_stack, sum = 0, 0
    pre_pipe = '('

    for i in range(len(pipe_list)):
        if(pipe_list[i] == '('):
            pipe_stack += 1
            pre_pipe = '('
        else: # pipe_list[i] == ')'
            if(pre_pipe == '('):
                pipe_stack -= 1
                sum += pipe_stack
                pre_pipe = ')'
            else:
                sum += 1
                pipe_stack -= 1
    return sum

print(solve())