L, P = map(int, input().split())
written_num = list(map(int, input().split()))
for wn in written_num:
    print(wn - L*P, end=' ')