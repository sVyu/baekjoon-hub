def solve():
    N = int(input())
    
    max_cnt, ans = 0, []
    for i in range(1, N+1):
        cnt, nums = 2, [N, i]
        while nums[-2]-nums[-1] >= 0:
            nums.append(nums[-2]-nums[-1])
            cnt += 1

        if max_cnt < cnt:
            max_cnt = cnt
            ans = nums

    print(max_cnt)
    print(*ans)

solve()