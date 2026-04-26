import sys
input = sys.stdin.readline

for _ in range(int(input())):
    credit_hours = 0
    sum = 0
    for i in range(int(input())):
        c, g = map(float, input().split())
        c = int(c)
        credit_hours += c
        sum += c * g

    print(credit_hours, round(sum/credit_hours, 1))