N = int(input())
card = list(map(int, input().split()))

ans = card[0]
pre_card = card[0]

for idx in range(1, N):
    if card[idx] != pre_card+1:
        ans += card[idx]

    pre_card = card[idx]

print(ans)