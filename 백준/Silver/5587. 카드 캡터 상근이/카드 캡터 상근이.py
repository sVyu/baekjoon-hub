n = int(input())

ns = sorted([int(input()) for _ in range(n)])
ns_have = [True]*(n)
ns_set = set(ns)

ms = sorted([i for i in range(1, 2*n+1) if i not in ns_set])
ms_have = [True]*(n)
# print(ms)

ans_n, ans_m = 0, 0
now_n, now_m = n, n
field_card = 0
sg_turn = True

while now_n > 0 and now_m > 0:
    pos = False

    if sg_turn:
        for i in range(n):
            if field_card < ns[i] and ns_have[i]:
                field_card = ns[i]
                ns_have[i] = False
                now_n -= 1
                pos = True
                break
    else:
        for i in range(n):
            if field_card < ms[i] and ms_have[i]:
                field_card = ms[i]
                ms_have[i] = False
                now_m -= 1
                pos = True
                break

    sg_turn = not sg_turn

    if not pos:
        field_card = 0

print(now_m, now_n, sep='\n')