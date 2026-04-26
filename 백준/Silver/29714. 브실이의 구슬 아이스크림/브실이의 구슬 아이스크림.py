from collections import defaultdict

input()
ns = list(map(int, input().split()))
cnts = defaultdict(int)
for n in ns:
    cnts[n] += 1
# print(cnts)

Q = int(input())
for _ in range(Q):
    As = list(map(int, input().split()))[1:]
    Bs = list(map(int, input().split()))[1:]

    pos = True
    dict_As = defaultdict(int)

    for a in As:
        dict_As[a] += 1

    for k in dict_As.keys():
        # print("cns[k]", cnts[k])
        if cnts[k] < dict_As[k]:
            pos = False
            break

    if pos:
        for k in dict_As.keys():
            cnts[k] -= dict_As[k]
            if not cnts[k]:
                del cnts[k]

        for b in Bs:
            cnts[b] += 1
    # print(cnts)

sums = sum(cnts.values())
print(sums)
if sums:
    for k, v in cnts.items():
        for _ in range(v):
            print(k, end=' ')