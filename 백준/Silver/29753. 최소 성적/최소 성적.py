def solve():
    d = dict({
        'A+':450,
        'A0':400,
        'B+':350,
        'B0':300,
        'C+':250,
        'C0':200,
        'D+':150,
        'D0':100,
        'F': 0,
    })

    N, X = input().split()
    N = int(N)
    # X = int(100*float(X))
    X = int(''.join(X.split('.')))
    # print(N, X)

    tot_grade, tot_ci = 0, 0
    for _ in range(N-1):
        ci, gi = input().split()
        ci = int(ci)

        tot_grade += ci*d[gi]
        tot_ci += ci

    ci = int(input())
    tot_ci += ci

    for k, v in sorted(d.items(), key=lambda x:(x[1])):
        # print(k, v)
        if (tot_grade + ci*v)//tot_ci > X:
            print(k)
            return

    print("impossible")

solve()