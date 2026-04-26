N = int(input())
qs = sorted(list(map(int, input().split())))

def solve():
    len_qs = len(qs)
    for k in range(len_qs):
        if qs[k] >= len_qs-k:
            return len_qs-k
    return 0

print(solve())