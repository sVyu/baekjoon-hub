import sys
sys.setrecursionlimit(10**7)

def post_order(vals, idx_from, idx_to):
    if idx_from <= idx_to:
        # print(idx_from, idx_to)
        std = vals[idx_from]
        next_std_idx, find = idx_from+1, False

        # std보다 다 작을 때를 가정해 idx_to 값으로 초기화
        next_std_idx = idx_to
        # std 기준으로 제일 처음 만나는 큰 수의 idx
        for next_std_idx in range(idx_from+1, idx_to+1):
            if vals[next_std_idx] > std:
                find = True
                break
        # std보다 다 작으면 next_std_idx+1
        if not find:
            next_std_idx += 1

        # 후순위
        # L
        post_order(vals, idx_from+1, next_std_idx-1)
        # R
        post_order(vals, next_std_idx, idx_to)
        # parent
        print(std)

def solve():
    vals = sys.stdin.readlines()
    for idx in range(len(vals)):
        vals[idx] = int(vals[idx])
    # print(vals)
    post_order(vals, 0, len(vals)-1)

solve()