ans = [0]*10
for _ in range(5):
    n = int(input())
    if ans[n]:
        ans[n] = 0
    else:
        ans[n] = 1

for i in range(10):
    if ans[i]:
        print(i)
        break