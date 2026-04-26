import sys
input = sys.stdin.readline

def solve():
    N, M = map(int, input().split())
    nums = list(map(int, input().split()))
    sums = [0]*M
    sums[0] = nums[0]
    for i in range(M):
        sums[i] = sums[i-1] + nums[i]
    # print(sums)

    for _ in range(N):
        n = int(input())
        if n > sums[M-1]:
            print("Go away!")
            continue

        ans = -1
        l, r = 0, M-1
        while l <= r:
            mid = (l+r)//2
            if sums[mid] >= n:
                ans = mid
                r = mid-1
            else:
                l = mid+1
        print(ans+1)

solve()