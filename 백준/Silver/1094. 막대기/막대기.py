num = int(input())
cnt = 0

while num >= 1:
    cnt += num % 2
    num //= 2
print(cnt)