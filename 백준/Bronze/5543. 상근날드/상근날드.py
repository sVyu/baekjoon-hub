import sys
input = sys.stdin.readline

min_burger_price, min_beverage_price = 2000, 2000
for _ in range(3):
    burger_price = int(input())
    if min_burger_price > burger_price:
        min_burger_price = burger_price
for _ in range(2):
    beverage_price = int(input())
    if min_beverage_price > beverage_price:
        min_beverage_price = beverage_price

print(min_burger_price + min_beverage_price - 50)