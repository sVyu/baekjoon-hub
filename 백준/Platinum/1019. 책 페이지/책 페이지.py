def solve():
    N = int(input())
    ans = [0]*10

    for c in list(map(int, str(N))):
        ans[c] += 1

    pw = len(str(N))-1
    # print(pw)

    cnts = [1]*pw
    for p in range(1, pw):
        cnts[p] = cnts[p-1]*10 + 10**p
    # print(cnts)

    for p in range(pw, -1, -1):
        power_of_ten = 10**p
        quo = N // power_of_ten # 몫
        N %= power_of_ten

        for i in range(quo):
            ans[i] += power_of_ten
            for j in range(10):
                ans[j] += cnts[p-1] if p >= 1 else 0

        ans[0] -= power_of_ten
        ans[quo] += N

    print(*ans)

solve()