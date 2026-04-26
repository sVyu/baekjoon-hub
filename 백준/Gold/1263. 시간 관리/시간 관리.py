import sys
input = sys.stdin.readline

N = int(input())
time_list = [list(map(int, input().split())) for _ in range(N)]
time_list = sorted(time_list, key=lambda x:(x[1], x[0]))
# print(time_list)

ans = time_list[0][1] - time_list[0][0]
# print(ans)
ans_check = True

total_time = ans
if ans < 0: print(-1)
else:
    for Ti, Si in time_list:
        total_time += Ti

        if total_time > Si:
            time_gab = total_time - Si
            ans -= time_gab
            total_time -= time_gab

            if ans < 0:
                ans_check = False
                break
        # print(Ti, total_time, Si, ans)

    if ans_check: print(ans)
    else: print(-1)