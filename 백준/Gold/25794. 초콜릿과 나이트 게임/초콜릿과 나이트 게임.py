X, Y = map(int, input().split())
if X == 0 or Y == 0:
    print(7)
    k = max(X, Y)
    print(k, 0)
    print(k, k)
    print(k, 2*k)
    print(0, 2*k)
    print(-k, 2*k)
    print(-k, k)
    print(-0, k)
elif X == Y:
    print(7)
    print(X, Y)
    print(2*X, 0)
    print(3*X, -Y)
    print(2*X, -2*Y)
    print(X, -3*Y)
    print(0, -2*Y)
    print(X, -Y)
else:
    print(15)
    ## X 2  / Y 1
    x, y = 0, 0
    x -= Y; y += X
    print(x, y)
    x += X; y -= Y
    print(x, y)

    x += Y; y += X
    print(x, y)
    x += Y; y -= X
    print(x, y)

    x += X; y += Y
    print(x, y)
    x -= Y; y -= X
    print(x, y)

    x += X; y -= Y
    print(x, y)
    x -= X; y -= Y
    print(x, y)

    x += Y; y -= X
    print(x, y)
    x -= X; y += Y
    print(x, y)

    x -= Y; y -= X
    print(x, y)
    x -= Y; y += X
    print(x, y)

    x -= X; y -= Y
    print(x, y)
    x += Y; y += X
    print(x, y)
    x += X; y += Y
    print(x, y)