b, c, a1, a2 = map(int, input().split())
n = [0]*1001
n[0], n[1] = a1, a2
for idx in range(2, 1001):
    n[idx] = b*n[idx-1] + c*n[idx-2]

print(n[-1]/n[-2])