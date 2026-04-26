def btr(now_idx, rest_n, ns, ans, sum_set):
    for val in range(0, rest_n+1):
        ns[now_idx] = val
        if now_idx < 3:
            btr(now_idx+1, rest_n-val, ns, ans, sum_set)
        else:
            ns[3] = rest_n
            now_sum = ns[0] + 5*ns[1] + 10*ns[2] + 50*ns[3]
            if now_sum not in sum_set:
                sum_set.add(now_sum)
                ans[0] += 1

def solve():
    N = int(input())
    ns = [0]*4
    ans = [0]
    sum_set = set()

    btr(0, N, ns, ans, sum_set)
    print(ans[0])

solve()