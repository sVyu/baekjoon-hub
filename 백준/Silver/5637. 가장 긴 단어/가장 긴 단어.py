import sys
input = sys.stdin.readline

word, ml = '', 0
end = False

while not end:
    for ss in list(input().split()):
        w = ''
        for i in range(len(ss)):
            c = ss[i]
            if (65 <= ord(c) < 91) or (97 <= ord(c) < 123) or (c == '-'):
                w += c
            else:
                len_w = len(w)
                if ml < len_w:
                    ml = len_w
                    word = w
                w = ''

        if w != '':
            if w == 'E-N-D':
                end = True
                break
            len_w = len(w)
            if ml < len_w:
                ml = len_w
                word = w

print(word.lower())