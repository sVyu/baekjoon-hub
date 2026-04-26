def leap_year(n):
    if n % 400 == 0:
        return True
    elif n % 100 == 0:
        return False
    elif n % 4 == 0:
        return True

def solve():
    now = list(map(int, input().split()))
    target = list(map(int, input().split()))

    # 1 ~ 12 (윤년은 따로 계산)
    total_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    # 천 년 이상
    if (target[0] - now[0]) > 1000:
        print("gg")
        return
    elif (target[0] - now[0]) == 1000:
        if target[1] > now[1]:
            print("gg")
            return
        elif target[1] == now[1]:
            if target[2] >= now[2]:
                print("gg")
                return

    # 미만
    ans = 0
    while now[0] != target[0] or now[1] != target[1]:
        if (now[1] == 2) and leap_year(now[0]):
            ans += 1
        
        ans += total_days[now[1]]
        now[1] = (now[1])%12 + 1
        if now[1] == 1:
            now[0] += 1
        # print(ans)

    ans += (target[2] - now[2])
    print(f'D-{ans}')

solve()