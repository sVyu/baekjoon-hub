def solve():
    N = int(input())
    nums = list(map(int, input().split()))
    s = [nums[0]] + [0]*(N-1)

    for i in range(1, N):
        s[i] = s[i-1] + nums[i]
    # print(s)

    ans = 0
    # 머리 
    for i in range(N-2):
        # 머리가 최대한의 가슴보다 크거나 같은 경우
        if (s[i] >= (s[N-2]-s[i])):
            break
        # print("i", i)

        pos_idx = [-1, -1]
        # 조건을 만족하는 최소한의 가슴 idx
        l, r = i+1, N-2
        while l <= r:
            mid = (l+r)//2
            # print("[1]", l, r, mid)
            # 머리 < 배 < 가슴
            if s[i] < (s[N-1] - s[mid]) < (s[mid]-s[i]):
                r = mid-1
                pos_idx[0] = mid
            else:
                # 머리 < 배
                if s[i] < (s[N-1] - s[mid]):
                    l = mid+1
                else:
                    r = mid-1

        # 조건을 만족하는 최대한의 가슴 idx
        l, r = i+1, N-2
        while l <= r:
            mid = (l+r)//2
            # print("[2]", l, r, mid)

            # 머리 < 배 < 가슴
            if s[i] < (s[N-1] - s[mid]) < (s[mid]-s[i]):
                l = mid+1
                pos_idx[1] = mid
            else:
                # 머리 < 배
                if s[i] < (s[N-1] - s[mid]):
                    l = mid+1
                else:
                    r = mid-1

        # print(pos_idx)
        # 만족하는 경우가 없으면 break (continue로 진행해도 무의미)
        if -1 in pos_idx:
            break
        else:
            ans += pos_idx[1]-pos_idx[0]+1

    print(ans)

solve()