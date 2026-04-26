N, M = map(int, input().split())
sub_cnt = min((N-1)//2, (M-1)//2)
# print("sub_cnt:", sub_cnt)

# 동서남북 껍데기 몇 번 제거할 수 있는지 (subbed_N/M은 최대 2를 가짐)
subbed_N, subbed_M = N-sub_cnt*2, M-sub_cnt*2
if subbed_N == 1 or subbed_M == 1:
    print(N-1-sub_cnt, M-1-sub_cnt)
else: # subbed_N == 2 or subbed_M == 2:
    print(sub_cnt, sub_cnt+1)