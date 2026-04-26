s = int(input())
if s % 10 == 0:
    print(s//100 + 10)
else:
    print(s//10 + s%10)