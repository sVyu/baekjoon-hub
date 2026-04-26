def inverse(n, X):
    # b^(X-2) ≡ b^(-1) (mod X)
    target = X-2
    bins = []
    while target > 0:
        bins.append(target%2)
        target//=2
    # print("bins", bins)

    len_bins = len(bins)
    muls = [0]*len_bins
    muls[0] = n % X
    for i in range(1, len_bins):
        muls[i] = (muls[i-1]**2) % X
        # muls[i] = ((muls[i-1]%X)**2) % X
    # print("muls", muls)

    inverse_val = 1
    for i in range(len_bins):
        if bins[i]:
            inverse_val = (inverse_val * muls[i]) % X
    # print("inverse_val", inverse_val)
    return inverse_val

def solve():
    X = int(1e9)+7
    ans = 0
    for _ in range(int(input())):
        Ni, Si = map(int, input().split())
        # E(X + Y) = E(X) + E(Y)
        ans += Si*inverse(Ni, X)
    print(ans % X)

solve()