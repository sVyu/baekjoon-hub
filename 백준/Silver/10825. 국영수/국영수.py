import sys
input = sys.stdin.readline

N = int(input())
strs = [list(input().rstrip().split()) for _ in range(N)]
d = dict()
for i in range(N):
    d[strs[i][0]] = [int(strs[i][k]) for k in range(1, 4)]
# print(d)

d = list(d.items())
# print(d)

d = sorted(d, key=lambda x:(-x[1][0], x[1][1], -x[1][2], x[0]))
print(*(d[i][0] for i in range(N)), sep='\n')