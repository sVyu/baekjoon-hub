# 참고 : https://baby-ohgu.tistory.com/30
def solve():
    N = int(input())
    nums = sorted(list(map(int, input().split())))

    ans = 0
    for i in range(N):
        tmp = nums[:i] + nums[i+1:]
        l, r = 0, N-2

        while l < r:
            now = tmp[l] + tmp[r]
            if now == nums[i]:
                ans += 1
                break

            elif now < nums[i]:
                l += 1
            else:
                r -= 1

    print(ans)

solve()