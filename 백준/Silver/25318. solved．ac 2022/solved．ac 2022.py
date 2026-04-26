def cal_time(info):
    Y, M, D = map(int, info[0].split('/'))
    h, m, s = map(int, info[1].split(':'))

    tot_day = 365*(Y-1) + (D-1)
    now_M = 1
    while now_M < M:
        if now_M in [1, 3, 5, 7, 8, 10, 12]:
            tot_day += 31
        elif now_M in [4, 6, 9, 11]:
            tot_day += 30
        else:
            tot_day += 28
        now_M += 1

    if (Y >= 2021) or (Y >= 2020 and M >= 3):
        tot_day += 1

    tot_time = tot_day*86400 + 3600*h + 60*m + s
    return [tot_time, int(info[2])]

def solve():
    N = int(input())
    if N == 0:
        print(0)
        return

    infos = [list(input().split()) for _ in range(N)]
    infos = [cal_time(info) for info in infos]
    # print(infos)

    # 31536000 == 365 * 86400
    ps = [max(0.5**((infos[N-1][0]-infos[i][0])/31536000), 0.9**((N-1)-i)) for i in range(N)]
    # print(ps)

    X = sum([ps[i] * infos[i][1] for i in range(N)])/sum(ps)
    print(int(X*10+5)//10)

solve()