def solve():
    N = int(input())
    rs = [input() for _ in range(N)]
    pre_end, next_first = '_', '_'

    for i in range(N):
        if rs[i] == '?':
            if i > 0:
                pre_end = rs[i-1][-1]
            if i < N-1:
                next_first = rs[i+1][0]
            break

    rs_set = set(rs)
    # print(rs_set)

    M = int(input())
    ws = [input() for _ in range(M)]
    if N == 1:
        print(ws[0])
        return

    for w in ws:
        if (w not in rs_set):
            if ((pre_end == '_') and (w[-1] == next_first)):
                print(w)
                break
            
            if ((next_first != '_') and (w[0] == pre_end) and (w[-1] == next_first)):
                print(w)
                break

            if ((next_first == '_') and (w[0] == pre_end)):
                print(w)
                break
solve()