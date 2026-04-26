import sys
input = sys.stdin.readline

for _ in range(int(input())):
    s = list(input().rstrip())
    len_s = len(s)
    ans = 0

    # sp == s prime
    sp = s[:(len_s-1)//3+1]
    rev_sp = sp[::-1]

    if len_s % 3 == 0:
        if s == sp + rev_sp + sp:
            ans = 1
    elif len_s % 3 == 2:
        if s == sp + rev_sp[1:] + sp: 
            ans = 1
        elif s == sp + rev_sp + sp[1:]:
            ans = 1
    else:
        if s == sp + rev_sp[1:] + sp[1:]:
            ans = 1

    print(ans)