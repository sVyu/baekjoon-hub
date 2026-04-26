N = int(input())
n = list(map(int, input().split()))
new_n = sorted(n)
n_set = set(n)

sieve_n = [0] * (new_n[-1]+1)
len_sieve_n = len(sieve_n)

for k in n:
    # if sieve_n[k] == 0:
    for kk in range(2*k , len_sieve_n, k):
        sieve_n[kk] -= 1
        if kk in n_set:
            sieve_n[k] += 1

# print(sieve_n)
print(*[sieve_n[i] for i in n])