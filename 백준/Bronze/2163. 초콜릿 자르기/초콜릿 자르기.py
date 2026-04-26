a, b = map(int, input().split())
if a > b:
    a, b = b, a

print((b-1)+((a-1)*b))