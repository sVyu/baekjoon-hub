import sys
input = sys.stdin.readline

while True:
    S = input().rstrip()
    if S == 'end':
        break
    # print(S)

    pos = True
    vowel_cnt = 0
    cond2 = [0, 0]
    pre_s = ''

    for s in S:
        if s in "aeiou":
            vowel_cnt += 1
            cond2[0] += 1
            cond2[1] = 0
        else:
            cond2[0] = 0
            cond2[1] += 1

        if cond2[0] == 3 or cond2[1] == 3:
            pos = False
            break

        if pre_s == s:
            if s in 'eo':
                continue
            pos = False
            break
        pre_s = s

    if vowel_cnt == 0:
        pos = False

    print(f'<{S}> is ', '' if pos else 'not ', 'acceptable.', sep='')