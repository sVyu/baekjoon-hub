diags = [[w**2+h**2, h, w] for w in range(1, 151) for h in range(1, 151) if w > h]
diags.sort(key=lambda x:(x[0], x[1]))
len_diags = len(diags)
# print(diags)

x, y = map(int, input().split())
while x|y:
    for i in range(len_diags):
        d, h, w = diags[i]
        if h == x and y == w:
            print(diags[i+1][1], diags[i+1][2])
    x, y = map(int, input().split())