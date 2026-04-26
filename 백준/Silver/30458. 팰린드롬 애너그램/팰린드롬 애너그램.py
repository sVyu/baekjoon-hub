import sys
input = sys.stdin.readline

N = int(input())
ss = list(input().rstrip())

left, right = [0]*26, [0]*26
for i in range(N//2):
    left[ord(ss[i])-97] += 1

for j in range(-(N//2), 0, 1):
    right[ord(ss[j])-97] += 1

pos = True
for i in range(26):
    if (left[i]+right[i]) % 2:
        pos = False
        break

print('Yes' if pos else 'No')