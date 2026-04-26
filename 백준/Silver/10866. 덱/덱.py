from collections import deque
import sys
input = sys.stdin.readline

que = deque()

command_num = int(input())
for i in range(command_num):
    command_list = list(map(str, input().split()))
    if(command_list[0] == 'push_front'): que.appendleft(int(command_list[1]))
    elif(command_list[0] == 'push_back'): que.append(int(command_list[1]))
    elif(command_list[0] == 'pop_front'):
        if(len(que) == 0): print(-1)
        else: print(que.popleft())
    elif(command_list[0] == 'pop_back'):
        if(len(que) == 0): print(-1)
        else: print(que.pop())

    elif(command_list[0] == 'size'): print(len(que))
    elif(command_list[0] == 'empty'):
        if(len(que) == 0): print(1)
        else: print(0)
    elif(command_list[0] == 'front'):
        if(len(que) == 0): print(-1)
        else: print(que[0])
    elif(command_list[0] == 'back'):
        if(len(que) == 0): print(-1)
        else: print(que[-1])