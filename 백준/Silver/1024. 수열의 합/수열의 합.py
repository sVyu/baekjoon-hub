def solve():
    N, L = map(int, input().split())
    for i in range(L, 101):
        # 리스트의 첫 숫자 k를 계산해서 조건에 부합하는지 체크
        k = (N/i)-(i-1)/2
        if k >= 0 and k == float(int(k)):
            # print(i, k)
            for ans_num in range(int(k), int(k)+i):
                print(ans_num, end=' ')
            return

    print(-1)

solve()