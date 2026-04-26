import sys
input = sys.stdin.readline

for _ in range(int(input())):
    max_price, max_player_name = 0, ''
    for _ in range(int(input())):
        val, name = map(str, input().split())
        val = int(val)
        if max_price < val :
            max_price = val
            max_player_name = name
    print(max_player_name)