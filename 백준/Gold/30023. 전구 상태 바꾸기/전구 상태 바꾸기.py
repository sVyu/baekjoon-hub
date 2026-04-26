import sys
input = sys.stdin.readline

N = int(input())
# color, rotation
cols = list(input().rstrip())
# print(cols)
rot = ['R', 'G', 'B']

def transform(col):
    if col == 'R': return 'G'
    elif col == 'G': return 'B'
    else: return 'R'

ans = int(4e5)
for target_col in rot:
    tmp_cols = cols[:]
    pos = True
    cnt = 0
    for i in range(N-2):
        if i == N-3:
            if not (tmp_cols[-3] == tmp_cols[-2] == tmp_cols[-1]):
                pos = False
                break
        while tmp_cols[i] != target_col:
            tmp_cols[i] = transform(tmp_cols[i])
            tmp_cols[i+1] = transform(tmp_cols[i+1])
            tmp_cols[i+2] = transform(tmp_cols[i+2])
            cnt += 1
            # input()
    if pos:
        ans = min(ans, cnt)

print(ans if ans != int(4e5) else -1)