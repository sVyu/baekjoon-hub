import itertools

num = int(input())
num_list = list(map(int, input().split()))

ans = 0
for tmp_num_list in itertools.permutations(num_list, num):
    # print(tmp_num_list)
    gab = 0
    for idx in range(1, num):
        gab += abs(tmp_num_list[idx] - tmp_num_list[idx-1])
    if ans < gab : ans = gab

print(ans)