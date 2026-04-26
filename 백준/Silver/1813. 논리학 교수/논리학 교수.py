N = int(input())

cnts = [0]*51
for n in list(map(int, input().split())):
  cnts[n] += 1

ans = -1
for n in range(50, -1, -1):
  if cnts[n] == n:
    ans = n
    break

print(ans)