import sys
input = sys.stdin.readline

N = int(input())
total_T, ans = 0, 1000000
work_list = [list(map(int, input().split())) for _ in range(N)]
work_list = sorted(work_list, key=lambda x:x[1])
work_done_check = True

for idx in range(N):
    T_i, S_i = work_list[idx]
    total_T += T_i
    # print(T_i, total_T, S_i)
    if total_T > S_i:
        work_done_check = False
        break
    else:
        ans = min(S_i - total_T, ans)

if work_done_check: print(ans)
else: print(-1)