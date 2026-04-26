from collections import deque
import sys

input = sys.stdin.readline
num = int(input())

queue = deque()
# queue = deque([])
# print(queue)
for _ in range(num):
    command_list = list(map(str, input().split()))
    # print("command_list :", command_list)
    if(command_list[0] == 'push'):
        queue.append(int(command_list[1]))
        # print(command_list[1])
    elif(command_list[0] == 'pop'):
        if(len(queue) == 0): print(-1)
        else:
            pop_value = queue.popleft()
            print(pop_value)
    elif(command_list[0] == 'size'):
        print(len(queue))
    elif(command_list[0] == 'empty'):
        if(len(queue) == 0): print(1)
        else: print(0)
    elif(command_list[0] == 'front'):
        if(len(queue) == 0): print(-1)
        else:
            # pop_value = queue.popleft()
            # print(pop_value)
            # queue.appendleft(pop_value)
            print(queue[0])
    else: # back
        if(len(queue) == 0): print(-1)
        else:
            # pop_value = queue.pop()
            # print(pop_value)
            # queue.append(pop_value)
            print(queue[-1])