from collections import defaultdict

def solve():
    N, K = map(int, input().split())
    grades = defaultdict(list)

    for _ in range(N):
        # num, gold, silver, bronze
        n, g, s, b = map(int, input().split())
        grades[n] = [g, s, b]
    # print(grades)

    grades = sorted(grades.items(), key=lambda x:(-x[1][0], -x[1][1], -x[1][2]))
    # print(grades)

    pre_g, ans, same_cnt = [-1, -1, -1], 0, 0
    for i in range(N):
        if pre_g != grades[i][1]:
            pre_g = grades[i][1]
            ans += 1 + same_cnt
            same_cnt = 0
        else:
            same_cnt += 1

        if grades[i][0] == K:
            print(ans)
            return

solve()