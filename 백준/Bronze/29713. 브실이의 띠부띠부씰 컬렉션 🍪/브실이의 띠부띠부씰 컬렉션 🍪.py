input()
s = list(input())
# cnts
c = [0]*27
for a in s:
    c[ord(a)-64] += 1
# print(c)

print(min(c[2], c[18]//2, c[15], c[14], c[26], c[5]//2, c[19], c[9], c[12], c[22]))