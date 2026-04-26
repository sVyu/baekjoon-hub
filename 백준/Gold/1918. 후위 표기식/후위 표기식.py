from string import ascii_uppercase

exp = list(input())
# print(exp)

alpha = set(ascii_uppercase)
# print(upper)

ans = ""
symbols = []
depth = 0

for e in exp:
    if e in alpha:
        ans += e
    else:
        if e == '(':
            depth += 1
            continue

        elif e == ')':
            depth -= 1
            while symbols and symbols[-1][0] > depth:
                ans += symbols.pop()[1]
            continue

        elif e in ['+', '-']:
            while symbols and symbols[-1][0] >= depth:
                ans += symbols.pop()[1]
        else:
            while symbols and symbols[-1][0] >= depth and symbols[-1][1] in ['*', '/']:
                ans += symbols.pop()[1]

        symbols.append([depth, e])

while symbols:
    ans += symbols.pop()[1]

print(ans)