def solve():
    N, _, C, R = map(int, input().split())

    bs = list(map(int, input().split()))
    ss = list(map(int, input().split()))
    ps = list(map(int, input().split()))
    skills = [0]*N

    ans, combo, fatigue = 0, 0, 0

    for _ in range(N):
        i = int(input())
        if i:
            i -= 1
            fatigue += ps[i]
            if fatigue > 100:
                print(-1)
                return
            else:
                ans += bs[i]*(100+(combo*C))*(100+(skills[i]*ss[i]))//10000
                skills[i] += 1
            combo += 1

        else: # 휴식
            fatigue = max(0, fatigue-R)
            combo = 0
    print(ans)

solve()