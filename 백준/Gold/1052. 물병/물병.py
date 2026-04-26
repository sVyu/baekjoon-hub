N, K = map(int, input().split())
if N <= K:
    print(0)
else:
    n_list = [0] * 25
    idx = 0
    # binary num (reversed)
    while N > 0:
        n_list[idx] = N % 2
        N //= 2
        idx += 1
    # print(n_list)

    min_idx, ans = 0, 0
    while True:
        if sum(n_list) <= K:
            print(ans)
            break

        for idx in range(min_idx, 25):
            if n_list[idx] == 1:
                break
        n_list[idx] += 1
        ans += 2**idx
        while n_list[idx] == 2:
            n_list[idx] = 0
            n_list[idx+1] += 1
            idx += 1
        min_idx = idx
        # print(n_list)