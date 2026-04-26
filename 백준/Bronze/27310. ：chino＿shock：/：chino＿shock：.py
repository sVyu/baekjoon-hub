emoji = list(input())

colon, underbar = 0, 0
for e in emoji:
    if e == ':': colon += 1
    elif e == '_': underbar += 1

print(len(emoji) + colon + underbar*5)