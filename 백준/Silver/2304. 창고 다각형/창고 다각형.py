import sys
input = sys.stdin.readline

def solve():
    N = int(input())
    ps = sorted([list(map(int, input().split())) for _ in range(N)], key=lambda x:(x[0]))
    # print(ps)

    ans = 0
    max_h = -1
    # 가장 높은 기둥의 높이값 max_h 찾기
    for p in ps:
        max_h = max(max_h, p[1])
    # print(max_h)

    visited = False  # max_h 방문했는지 체크
    p_stack = []    # max_h 이후 p 값들 저장

    pre_l, pre_h = 0, 0
    for p in ps:
        # 최고 높이 만나기 전
        if not visited:
            if p[1] == max_h:
                visited = True
                p_stack.append([p[0]+1, p[1]])

            if pre_h < p[1]:
                ans += pre_h * (p[0] - pre_l)
                pre_l, pre_h = p[0], p[1]

        # 최고 높이 이후
        else:
            l, h = p
            l += 1
            while p_stack and p_stack[-1][1] <= h:
                p_stack.pop()
            p_stack.append([l, h])

    # print(p_stack)
    # print(ans)

    for l, h in p_stack:
        ans += h * (l-pre_l)
        pre_l = l

    # 마지막 처리
    print(ans)

solve()