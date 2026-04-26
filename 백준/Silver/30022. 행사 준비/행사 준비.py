import sys
input = sys.stdin.readline

N, A, B = map(int, input().split())
pqs = [list(map(int, input().split())) for _ in range(N)]
tmp_pqs = [(pqs[i][0]-pqs[i][1]) for i in range(N)]
tmp_pqs.sort(reverse=True)
# print(tmp_pqs)

print(sum(pqs[i][0] for i in range(N)) - sum(tmp_pqs[:B]))