sumWeight = 0
sumA = 0

for _ in range(int(input())):
    T, W, H, L = map(str, input().split())
    W, H, L = int(W), int(H), int(L)

    if T == 'A':
        cnt = (W//12)*(H//12)*(L//12)
        sumWeight += 1000 + 500*cnt
        sumA += cnt
    else:
        sumWeight += 6000

print(sumWeight, sumA*4000, sep='\n')