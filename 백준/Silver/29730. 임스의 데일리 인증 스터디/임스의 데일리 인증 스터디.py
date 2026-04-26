N = int(input())
boj, not_boj = [], []

for _ in range(N):
    s = input()
    if s[:7] == 'boj.kr/':
        boj.append(s)
    else:
        not_boj.append(s)
# print(boj, not_boj)

not_boj = sorted(not_boj, key=lambda x:(len(x), x))
boj = [[boj[i], int(boj[i][7:])] for i in range(len(boj))]
# print(boj)

boj = sorted(boj, key=lambda x:(x[1]))
# print(boj)

if not_boj:
    print(*not_boj, sep='\n')
print(*[boj[i][0] for i in range(len(boj))], sep='\n')