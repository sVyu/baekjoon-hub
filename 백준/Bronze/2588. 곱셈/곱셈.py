a = int(input())
b = int(input())
b_temp = b
c = []

while b_temp > 1:
    c.append(int(b_temp%10))
    b_temp /= 10

while len(c):
    print(a*c[0])
    del c[0]

print(a*b)