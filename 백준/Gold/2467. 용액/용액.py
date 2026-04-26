N = int(input())
# solutions
s = list(map(int, input().split()))

def solve():
    closest_sum = int(2e9)
    ans = []
    l, r = 0, N-1

    while l < r:
        abs_now_sum = abs(s[l] + s[r])

        if closest_sum > abs_now_sum:
            closest_sum = abs_now_sum
            ans = [s[l], s[r]]
            if closest_sum == 0:
                break

        if s[l] + s[r] < 0:
            l += 1

        else:  #s[l] + s[r] > 0:
            r -= 1

    # print(closest_sum)
    print(*ans)

solve()