import sys
input = sys.stdin.readline

N = int(input())
ns = [0] + list(map(int, input().split()))
on = [1]*(N+1)
Q = int(input())

total_per_min = sum(ns)
print(total_per_min)
for _ in range(Q):
    cmds = list(map(int, input().split()))
    if cmds[0] == 1:
        i = cmds[1]
        total_per_min -= ns[i]*on[i]
        ns[i] = cmds[2]
        total_per_min += ns[i]*on[i]
    else:
        i = cmds[1]
        if on[i]:
            total_per_min -= ns[i]
            on[i] = 0
        else:
            total_per_min += ns[i]
            on[i] = 1

    print(total_per_min)