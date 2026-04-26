num = int(input())
for i in range(num):
    print(' ' * i, end='')
    print('*' * (2*(num-i-1)+1))

for i in range(num-2, -1, -1):
    print(' ' * i, end='')
    print('*' * (2*(num-i-1)+1))