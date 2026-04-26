import sys
input = sys.stdin.readline

N, B, C = map(int, input().split())
n_list = list(map(int, input().split()))
n_list.extend([0])
# print(n_list)

if B <= C:
    print(sum(n_list)*B)
else:
    cnt_list = [[0]*(N+1) for _ in range(3)]
    cnt_list[0][0] = n_list[0]
    for idx in range(N):
        for x in range(2):
            min_val = min(cnt_list[x][idx], n_list[idx+1])
            cnt_list[x][idx] -= min_val
            cnt_list[x+1][idx+1] += min_val
            n_list[idx+1] -= min_val

        cnt_list[0][idx+1] = n_list[idx+1]
        n_list[idx+1] = 0

    # for x in range(3):
    #     print(cnt_list[x])
    print(sum(cnt_list[0])*B + sum(cnt_list[1])*(B+C) + sum(cnt_list[2])*(B+2*C))