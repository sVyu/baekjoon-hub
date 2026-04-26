def cal_n_base(n, base):
    if n == 0: return 0

    k = ""
    while n > 0:
        k += str(n % base)
        n //= base
    return k[::-1]

def solve():
    alphas = "HTCKG"
    tmp_ns = list(map(int, input().split()))
    ns = dict()
    for i in range(5):
        ns[alphas[i]] = tmp_ns[i]
    # print("ns", ns)
    base = sum(tmp_ns)%10
    if base <= 1:
        base = 10

    for _ in range(int(input())):
        tmp_ns = list(map(int, input().split()))
        for i in range(5):
            ns[alphas[i]] -= tmp_ns[i]
        # print(ns)

        sum_ns = sum(ns.values())
        print(f"{cal_n_base(sum_ns, base)}7H")

        if sum_ns == 0:
            print("NULL")
            continue
        else:
            vals = sorted(ns.items(), key=lambda x: (-x[1], x[0]))
            for i in range(5):
                if vals[i][1] == 0:
                    break
                print(vals[i][0], end="")
            print()

            base = sum_ns % 10
            if base <= 1:
                base = 10

solve()