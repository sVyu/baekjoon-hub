a, b, c = map(int, input().split())
gap = int(input())

c += gap
if c >= 60:
    b += int(c/60)
    c %= 60

if b >= 60:
    a += int(b/60)
    b %= 60

if a >= 24:
    a %= 24

print(a, b, c)