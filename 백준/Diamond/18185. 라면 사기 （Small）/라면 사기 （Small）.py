N = int(input())
list_n = list(map(int, input().split()))
list_block = [0]*3

for idx_from in range(N):
    gab = min(2, N-1-idx_from)
    # print(gab)
    tmp_gab = gab
    tmp_list_n = list_n[idx_from:idx_from+gab+1].copy()
    tmp_list_block = [0]*(tmp_gab+1)
    # print(tmp_list_n, tmp_list_block)

    while tmp_gab >= 0:
        min_val = min(tmp_list_n[:tmp_gab+1])
        # print(min_val)
        for tmp_idx in range(tmp_gab+1):
            tmp_list_n[tmp_idx] -= min_val
        # print(tmp_list_n)

        tmp_list_block[tmp_gab] += min_val
        tmp_gab -= 1
    # print(tmp_list_block)

    if gab == 2:
        if list_n[idx_from+1] > list_n[idx_from+2]:
            # val = min(list_n[idx_from+1]-list_n[idx_from+2], tmp_list_block[2])
            val = min(tmp_list_n[1]-tmp_list_n[2], tmp_list_block[2])
            tmp_list_block[2] -= val
            tmp_list_block[1] += val
            tmp_list_n[2] += val
    # print(tmp_list_block)

    for tmp_idx in range(gab+1):
        list_block[tmp_idx] += tmp_list_block[tmp_idx]
        list_n[idx_from+tmp_idx] = tmp_list_n[tmp_idx]
    # print(list_block)
# print(list_block)
print(list_block[0]*3 + list_block[1]*5 + list_block[2]*7)