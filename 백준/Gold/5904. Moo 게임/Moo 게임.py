N = int(input())
N -= 1
level = 0
len_s = 3

while N >= len_s:
    level += 1
    len_s = 2*len_s + (3+level)

def moo(len_s, M, level):
    if level == 0:
        return 'm' if M == 0 else 'o'

    # ll : left limit
    mid = 3+level
    ll = (len_s-mid)//2
    rl = ll + (3+level)

    if M < ll:
        return moo(ll, M, level-1)
    elif ll <= M < rl:
        return moo(M, M-ll, 0)
    else:
        return moo(len_s-rl, M-rl, level-1)

print(moo(len_s, N, level))