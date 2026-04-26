n, m = map(int, input().split())
if (n*m) % 2 == 0:
    print(n*m)
else:
    print(n*m-1)

if n % 2 == 0:
    k = 1
    for y in range(1, m+1):
        print(k, y)
    k += 1
    while k < n:
        for y in range(m, 1, -1):
            print(k, y)
        k += 1

        for y in range(2, m+1):
            print(k, y)
        k += 1
    
    for y in range(m, 0, -1):
        print(k, y)
    
    for x in range(k-1, 1, -1):
        print(x, 1)

elif m % 2 == 0:
    k = 1
    for x in range(1, n+1):
        print(x, k)

    k += 1
    while k < m:
        for x in range(n, 1, -1):
            print(x, k)
        k += 1

        for x in range(2, n+1):
            print(x, k)
        k += 1
    
    for x in range(n, 0, -1):
        print(x, k)

    for y in range(k-1, 1, -1):
        print(1, y)

else:
    for y in range(1, m+1):
        print(1, y)

    for x in range(2, n+1):
        print(x, m)

    ky = m-1
    while ky > 2:
        for x in range(n, 1, -1):
            print(x, ky)
        
        ky -= 1
        for x in range(2, n+1):
            print(x, ky)
        
        ky -= 1

    kx = n
    while kx > 4:
        for y in range(2, 0, -1):
            print(kx, y)
        kx -= 1
        
        for y in range(1, 3):
            print(kx, y)
        kx -= 1
    
    print(3, 2)
    print(3, 1)
    print(2, 1)