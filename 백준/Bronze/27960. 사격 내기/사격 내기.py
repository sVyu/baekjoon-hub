def make_bins(n):
    bins = [0]*10
    for idx in range(0, 10):
        bins[idx] = n%2
        n //= 2
        if n == 0:
            break
    return bins

def solve():
    A, B = map(int, input().split())
    binsA = make_bins(A)
    binsB = make_bins(B)

    ans, val = 0, 1
    for i in range(10):
        if binsA[i] + binsB[i] == 1:
            ans += val
        val *= 2

    print(ans)

solve()