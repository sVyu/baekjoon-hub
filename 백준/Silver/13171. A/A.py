A, X = int(input()), int(input())
mod = int(1e9+7)
# print(mod)

bins, tmp_X = [], X
while tmp_X > 0:
    bins.append(tmp_X%2)
    tmp_X //= 2
# print(bins)

len_bins = len(bins)
muls = [0]*len_bins
muls[0] = (A%mod)
for i in range(1, len_bins):
    muls[i] = (muls[i-1]**2)%mod
# print(muls)

ans = 1
for i in range(len_bins):
    if bins[i] == 1:
        ans = (ans*muls[i])%mod
print(ans)