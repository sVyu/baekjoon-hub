def solve():
    S = list(input())
    len_S = len(S)

    # 전체 검사
    for i in range(len_S//2):
        if S[i] != S[len_S-1-i]:
            print(len_S)
            return

    # 부분 검사
    # 하나만 다른 부분이 있어도 가능
    pre_A = S[0]
    pos = False
    for i in range((len_S//2)+1):
        if (S[i] != pre_A) or (S[len_S-1-i] != pre_A):
            pos = True
            break

    print(len_S-1 if pos else -1)

solve()