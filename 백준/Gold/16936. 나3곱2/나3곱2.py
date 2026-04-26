N = int(input())
ns = list(map(int, input().split()))

nsets = [set(n for n in ns)]
# print(nsets)

i, div_val = 0, 3
while nsets[i]:
    nsets.append(set())
    remove_set = set()
    for a in nsets[i]:
        if a % div_val == 0:
            remove_set.add(a)
            nsets[i+1].add(a)
            # print("a", a)

    for a in remove_set:
        nsets[i].remove(a)

    i += 1
    div_val *= 3
# print(nsets)

for s in nsets[::-1][1:]:
    print(*sorted(s), end=' ')