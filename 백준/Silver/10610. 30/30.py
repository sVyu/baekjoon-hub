N = sorted(list(map(int, input())), reverse=True)
# print(N)

if sum(N) % 3 == 0 and N[-1] == 0:
    print(*N, sep='')
else:
    print(-1)