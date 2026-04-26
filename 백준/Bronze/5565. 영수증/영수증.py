import sys
input = sys.stdin.readline

target_price = int(input())
for _ in range(9):
    target_price -= int(input())
print(target_price)