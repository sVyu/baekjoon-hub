def base(n, b):
    s = []
    while n > 0:
        s.append(n%b)
        n //= b
    return s

for _ in range(int(input())):
    n = int(input())
    pos = False
    for B in range(2, 65):
        new_n = base(n, B)
        if new_n == new_n[::-1]:
            pos = True
            break

    print(1 if pos else 0)