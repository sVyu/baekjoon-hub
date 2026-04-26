import sys
input = sys.stdin.readline

N = int(input())
ns = list(map(int, input().split()))

cnts = [0]*3
for n in ns:
    if n in [0, 1]:
        cnts[n] += 1
    else:
        cnts[2] += 1

# print(cnts)
print((cnts[0]-1)*cnts[0]//2 + 2*cnts[0]*cnts[1] + cnts[0]*cnts[2])