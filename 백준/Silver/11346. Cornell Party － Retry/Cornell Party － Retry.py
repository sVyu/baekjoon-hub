for _ in range(int(input())):
    s_set = set()
    [input() for _ in range(2)]
    for _ in range(2):
        for s in list(input().split()):
            s_set.add(s)
    print(len(s_set))