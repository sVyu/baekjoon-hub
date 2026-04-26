import sys
input = sys.stdin.readline

strs = sys.stdin.readlines()
strs = [s.rstrip().split() for s in strs]
strs[0] = strs[0][1:]
# print(strs)

ans = [int(s[::-1]) for ss in strs for s in ss]
print(*sorted(ans), sep='\n')