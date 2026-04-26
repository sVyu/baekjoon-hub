N = int(input())

repeat = True
while repeat:
    for i in range(2):
        if i == 0:
            if N > 0:
                d = dict()
                for s in "SML":
                    d[s] = []
                # print(d)
            else:
                repeat = False
                break

        for _ in range(N):
            s, c = list(input())
            d[s].append(c)
        # print(d)

        if i == 1:
            for s in "SML":
                d[s].sort()

            for s in "SML":
                for c in d[s]:
                    print(f'{s}{c}', end=' ')
            print()

        N = int(input())