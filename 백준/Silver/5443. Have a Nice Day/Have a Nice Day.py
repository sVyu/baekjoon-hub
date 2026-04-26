import sys
input = sys.stdin.readline
import itertools

def pos_check(ns):
    sum_ns = sum(ns)

    for k in range(1, 3):
        for idxs in itertools.combinations([0, 1, 2, 3], k):
            # print(idxs)
            tmp_ns = [ns[i] for i in idxs]
            if sum_ns == sum(tmp_ns)*2: return True
    return False

def solve():
    for _ in range(int(input())):
        D, M, Y = map(str, input().split())
        tmp_ns = list(map(int, ''.join([D, M, Y])))

        # 각 숫자가 동일한 횟수만큼 나오는지 체크
        cnt = [0]*10
        for n in tmp_ns:
            cnt[n] += 1
        # print(cnt)

        not_occured_same_time = False
        for n in tmp_ns[1:]:
            if cnt[n] != cnt[int(tmp_ns[0])]:
                print("no")        
                not_occured_same_time = True
                break

        if not_occured_same_time:
            continue

        D, M, Y = int(D), int(M), int(Y)
        ns = [D, M, Y//100, Y%100]
        # print(ns)
        print("yes" if pos_check(ns) else "no")

solve()