import sys
input = sys.stdin.readline

N, L = map(int, input().split())
max_cnt, how_many = 0, 0
for _ in range(N):
    ss = list(map(int, input().rstrip()))
    # print(ss)

    cnt = 0
    pre_color = -1
    for s in ss:
        if pre_color != s:
            if s == 1:
                cnt += 1
        pre_color = s

    if max_cnt < cnt:
        max_cnt = cnt
        how_many = 1
    elif max_cnt == cnt:
        how_many += 1

print(max_cnt, how_many)