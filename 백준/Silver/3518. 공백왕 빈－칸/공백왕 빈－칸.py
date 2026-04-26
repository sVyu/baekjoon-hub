import sys
lines = sys.stdin.readlines()
lines = [line.split() for line in lines]
# print(lines)

ans = [0]*90
for line in lines:
    i = 0
    for w in line:
        ans[i] = max(ans[i], len(w))
        i += 1

def fill(s, len_s, n):
    return s+' '*(n-len_s)

for line in lines:
    i = 0
    for w in line[:-1]:
        print(fill(w, len(w), ans[i]), end=' ')
        i += 1
    print(line[-1])