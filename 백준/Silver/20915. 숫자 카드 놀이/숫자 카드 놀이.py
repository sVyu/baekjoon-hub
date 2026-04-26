def solve():
    for _ in range(int(input())):
        ns = list(map(int, input()))
        for i in range(len(ns)):
            if ns[i] == 6:
                ns[i] = 9
        ns.sort(reverse=True)
        # print(ns)

        a, b = 0, 0
        for n in ns:
            if a <= b:
                a = 10*a+n
            else:
                b = 10*b+n
        print(a*b)

solve()