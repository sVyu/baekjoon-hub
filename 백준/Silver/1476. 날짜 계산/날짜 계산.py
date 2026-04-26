E, S, M = map(int, input().split())
tmp_E, tmp_S, tmp_M = 1, 1, 1
year = 1

# 1 ≤ E ≤ 15, 1 ≤ S ≤ 28, 1 ≤ M ≤ 19
while True:
    if tmp_E == E and tmp_S == S and tmp_M == M:
        # print(tmp_E, E, tmp_S, S, tmp_M, M)
        break
    else:
        year += 1
        tmp_E = (tmp_E % 15) + 1
        tmp_S = (tmp_S % 28) + 1
        tmp_M = (tmp_M % 19) + 1

print(year)