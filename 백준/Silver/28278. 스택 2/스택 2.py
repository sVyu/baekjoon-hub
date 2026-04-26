import sys
input = sys.stdin.readline

s = []
len_s = 0

N = int(input())
for _ in range(N):
    cmds = list(map(int, input().split()))
    if cmds[0] == 1:
        s.append(cmds[1])
        len_s += 1
    elif cmds[0] == 2:
        if s:
            print(s.pop())
            len_s -= 1
        else: print(-1)
    elif cmds[0] == 3:
        print(len_s)
    elif cmds[0] == 4:
        if s: print(0)
        else: print(1)
    else:
        if s: print(s[-1])
        else: print(-1)