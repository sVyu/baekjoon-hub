t = sorted([int(input()) for _ in range(3)])

if sum(t) == 180:
    if t[0] == t[1] or t[1] == t[2]:
        if t[1] == 60:
            print("Equilateral")
        else:
            print("Isosceles")
    else:
        print("Scalene")

else:
    print("Error")