i, j, max_val = -1, -1, -1
for k in range(9):
    ns = list(map(int, input().split()))
    for idx in range(9):
        if max_val < ns[idx]:
            max_val = ns[idx]
            i = k
            j = idx

print(max_val)
print(i+1, j+1)