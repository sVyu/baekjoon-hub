a, b = map(list, input().split())
a.reverse(), b.reverse()
a = 100 * int(a[0]) + 10 * int(a[1]) + int(a[2])
b = 100 * int(b[0]) + 10 * int(b[1]) + int(b[2])

if a > b : print(a)
else: print(b)