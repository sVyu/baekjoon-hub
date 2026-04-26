num = int(input())
for i in range(num):
    print('*' * (i+1), end='')
    print(' ' * 2*(num-i-1), end='')
    print('*' * (i+1))

for i in range(num-2, -1, -1):
    print('*' * (i+1), end='')
    print(' ' * 2*(num-i-1), end='')
    print('*' * (i+1))