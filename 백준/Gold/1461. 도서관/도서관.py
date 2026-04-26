def solve():
    N, M = map(int, input().split())
    nums = list(map(int, input().split()))

    # 양수 음수 분리 후 정렬
    pos, neg = [], []
    for n in nums:
        if n > 0: pos.append(n)
        else: neg.append(n)
    pos, neg = sorted(pos), sorted(neg, reverse=True)
    # print(pos, neg)

    # 제일 처음으로 처리해야할 인덱스 각각 계산
    # pos_idx, neg_idx
    len_pos, len_neg = len(pos), len(neg)
    pi, ni = (len_pos-1) % M, (len_neg-1) % M
    # print(pi, ni)

    # 한 배열이 마무리 될 때까지 반복
    ans = 0
    while pi < len_pos and ni < len_neg:
        if pos[pi] < (-neg[ni]):
            ans += pos[pi]*2
            pi += M
        else:
            ans += (-neg[ni])*2
            ni += M
    # print("[1]", ans)

    # pos 좌표들만 남은 경우
    while pi < len_pos:
        if pi != len_pos-1:
            ans += pos[pi]*2
            pi += M
        else:
            ans += pos[pi]
            break

    # neg 좌표들만 남은 경우
    while ni < len_neg:
        if ni != len_neg-1:
            ans += (-neg[ni])*2
            ni += M
        else:
            ans += (-neg[ni])
            break

    print(ans)

solve()