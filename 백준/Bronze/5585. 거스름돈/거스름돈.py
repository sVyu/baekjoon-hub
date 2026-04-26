n = 1000 - int(input())
coin_list = [500, 100, 50, 10, 5, 1]
coin_count = 0
for coin in coin_list:
    if n >= coin:
        coin_count += n // coin
        n %= coin

print(coin_count)