import sys
input = sys.stdin.readline

n, k = map(int, input().split())
coin_list = [int(input()) for _ in range(n)]
total_coin = 0

for coin in coin_list[::-1]:
    if k >= coin :
        total_coin += k // coin
        k %= coin

print(total_coin)