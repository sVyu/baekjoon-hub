def check2(x1, y1, p1, q1, x2, y2, p2, q2):
    if (y1 == q2) or (y2 == q1):
        if (x1 == p2) or (p1 == x2): return True
        return False
    return False

def check3(x1, y1, p1, q1, x2, y2, p2, q2):
    if (y1 == q2) or (y2 == q1):
        if ((x1 <= x2 < p1) or (x1 < p2 <= p1) or (x2 <= x1 < p2)):
            return True
        return False
    elif (x1 == p2) or (x2 == p1):
        if ((y1 <= y2 < q1) or (y1 < q2 <= q1) or (y2 <= y1 < q2)):
            return True
        return False
    return False

for _ in range(4):
    x1, y1, p1, q1, x2, y2, p2, q2 = map(int, input().split())

    if (p1 < x2) or (p2 < x1) or (q1 < y2) or (q2 < y1):
        print('d')
        continue

    if check2(x1, y1, p1, q1, x2, y2, p2, q2):
        print('c')
        continue

    if check3(x1, y1, p1, q1, x2, y2, p2, q2):
        print('b')
        continue

    print('a')