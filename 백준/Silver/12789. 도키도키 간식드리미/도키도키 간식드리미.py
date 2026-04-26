N = int(input())
ns = list(map(int, input().split()))
s = []
target = 1
idx = 0
pos = True

while pos:
    if s and s[-1] == target:
        s.pop()
        target += 1
    else:
        if idx >= N:
            pos = False
            break

        if ns[idx] == target:
            target += 1
        else:
            s.append(ns[idx])
        idx += 1

    if target > N:
        break

print("Nice" if pos else "Sad")