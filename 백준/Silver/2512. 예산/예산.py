def solve():
    N = int(input())
    nums = list(map(int, input().split()))
    limit = int(input())

    top, bot = max(nums), 0
    ans = 0
    while top >= bot:
        mid = (top+bot)//2

        now_sum = 0
        for n in nums:
            if mid >= n :
                now_sum += n
            else: # mid < n
                now_sum += mid

        if now_sum <= limit:
            ans = mid
            bot = mid+1
        else:
            top = mid-1

    print(ans)

solve()