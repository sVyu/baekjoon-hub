x, y = map(int, input().split())
a, b = (100-x), (100-y), 
c, d, q, r = (100-a-b), a*b, a*b//100, a*b%100

print(a, b, c, d, q, r)
print(c+q, r)