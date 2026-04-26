ns = sorted(list(map(int, input().split())))
d = dict()
d['A'] = ns[0]
d['B'] = ns[1]
d['C'] = ns[2]

for c in input():
    print(d[c], end=' ')