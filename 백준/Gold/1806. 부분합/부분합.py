N, S = map(int, input().split())
n = list(map(int, input().split()))

p1, p2 = 0, 0
sum_val = n[0]
min_dist = N+1

while p1 <= N-1:
    # 조건 충족
    if sum_val >= S:
        # 길이 최소값 갱신
        min_dist = min(min_dist, p2-p1+1)
        # print(p1, p2, min_dist, sum_val)
        # 못 줄이는 경우
        if p1 == N-1:
            break

        # p1과 p2가 같은 경우
        if p1 == p2:
            p2 += 1
            sum_val += n[p2]

        # 더 줄일 수 있는 경우
        sum_val -= n[p1]
        p1 += 1

    else:
        if p2 < N-1:
            p2 += 1
            sum_val += n[p2]
        else:
            break

# 정답 확인
print(min_dist if min_dist <= N else 0)