import sys
input = sys.stdin.readline

for _ in range(int(input())):
    n, m = map(int, input().split())
    count_zero = 0
    for num in range(n, m+1):
        num = list(str(num))
        for i in num:
            if i == '0':
                count_zero += 1

    print(count_zero) 