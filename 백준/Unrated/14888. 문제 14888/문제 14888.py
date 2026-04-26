def btr(idx, max_idx, ns, cmds, now_val):
    global min_ans, max_ans
    for i in range(4):
        if cmds[i]:
            cmds[i] -= 1

            if i == 0:      next_val = now_val+ns[idx]
            elif i == 1:    next_val = now_val-ns[idx]
            elif i == 2:    next_val = now_val*ns[idx]
            else:           next_val = int(now_val/ns[idx])

            if idx < max_idx:
                btr(idx+1, max_idx, ns, cmds, next_val)
            else:
                max_ans = max(max_ans, next_val)
                min_ans = min(min_ans, next_val)

            cmds[i] += 1

def solve():
    N = int(input())
    ns = list(map(int, input().split()))
    cmds = list(map(int, input().split()))

    global max_ans, min_ans
    max_ans, min_ans = -int(1e9), int(1e9)

    btr(1, N-1, ns, cmds, ns[0])
    print(max_ans, min_ans, sep='\n')

solve()