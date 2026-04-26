N1, N2 = map(int, input().split())
ants1, ants2 = list(input()), list(input())
ans = [[a, 0] for a in ants1[::-1]] + [[a, 1] for a in ants2]
# print(ans)

total_len = N1+N2
for _ in range(int(input())):
    pre_a, changing_idxs = -1, []
    for idx in range(total_len):
        if pre_a == 0 and ans[idx][1] == 1:
            changing_idxs.append(idx)
        pre_a = ans[idx][1]

    for idx in changing_idxs:
        ans[idx-1], ans[idx] = ans[idx], ans[idx-1]
    # print(ans)

print(''.join(a[0] for a in ans))