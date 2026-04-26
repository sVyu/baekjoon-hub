def solve():
    N = int(input())
    s = list(input())

    for i in range(1, N):
        # print(s[:i], s[-i:])

        diff_cnt = 0
        s1, s2 = s[:i], s[-i:]
        for k in range(i):
            if s1[k] != s2[k]:
                diff_cnt += 1
        if diff_cnt == 1:
            print("YES")
            return
    print("NO")

solve()