min_x, max_x = int(1e4), -int(1e4)
min_y, max_y = int(1e4), -int(1e4)

for _ in range(int(input())):
    x, y = map(int, input().split())
    min_x = min(min_x, x)
    max_x = max(max_x, x)
    min_y = min(min_y, y)
    max_y = max(max_y, y)

print((max_x - min_x)*(max_y - min_y))