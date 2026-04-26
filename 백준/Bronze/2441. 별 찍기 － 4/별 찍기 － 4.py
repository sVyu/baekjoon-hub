num = int(input())
for i in range(num, 0, -1):
    for _ in range(num-i):
        print(' ',end='')
    for _ in range(i):
        print('*', end='')
    print()