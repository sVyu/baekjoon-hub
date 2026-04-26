import sys
input = sys.stdin.readline

start, stop, step = 1, 1234567890123, 1
for _ in range(int(input())):
    cmds = list(map(int, input().split()))
    # print(cmds)
    if cmds[0] == 0:
        start += cmds[1]
        stop += cmds[1]
    elif cmds[0] == 1:
        start *= cmds[1]
        stop *= cmds[1]
        step *= cmds[1]
    elif cmds[0] == 2:
        start += step*cmds[1]
    else: #3
        print(start)