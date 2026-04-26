from collections import deque
import sys
input = sys.stdin.readline

def solve():
    que = deque()

    for _ in range(int(input())):
        command_list = list(map(str, input().split()))
        if(command_list[0] == 'push'):
            que.append(command_list[1])
        elif(command_list[0] == 'pop'):
            if(not que): print("-1")
            else: print(que.popleft())
        elif(command_list[0] == 'size'):
            print(len(que))
        elif(command_list[0] == 'empty'):
            if(not que): print("1")
            else: print("0")
        elif(command_list[0] == 'front'):
            if(not que): print("-1")
            else: print(que[0])
        else: # back
            if(not que): print("-1")
            else: print(que[-1])

solve()