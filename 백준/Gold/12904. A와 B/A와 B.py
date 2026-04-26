S = input()
T = input()
t, now = len(S), len(T)

l, r = 0, now-1
rev = False

while t < now:
    if not rev:
        if T[r] == 'B':
            rev = True
        r -= 1
    else:
        if T[l] == 'B':
            rev = False
        l += 1
    now -= 1

T = T[l:r+1][::-1 if rev else 1]
print(1 if S == T else 0)