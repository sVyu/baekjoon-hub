num = int(input())
for i in range(num):
    # left
    for _ in range(i):
        print(' ', end='')
    for _ in range(num-i-1):
        print('*', end='')
    
    # mid
    print('*', end='')

    # right
    for _ in range(num-i-1):
        print('*', end='')
    
    # '\n'
    print()