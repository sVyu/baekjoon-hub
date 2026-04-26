d = dict()

def rec(N):
    half_N = N //2
    if N == 1:
        d[1] = 0
    elif N % 2 == 0:
        if N not in d:
            d[N] = half_N**2 + 2*rec(half_N)
    else:
        if N not in d:
            d[N] = half_N*(half_N+1) + rec(half_N) + rec(half_N+1)

    return d[N]

print(rec(int(input())))