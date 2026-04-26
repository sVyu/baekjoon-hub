l = int(input())
zs1 = [  [200, 210, 220],
        [210, 220, 225],
        [220, 225, 230],
        [225, 230, 235],
        [230, 235, 245],
        [235, 245, 250]]

zs2 = [  [260, 265, 270],
        [265, 270, 275],
        [270, 275, 280],
        [275, 280, 285],
        [280, 285, 290],
        [285, 290, 295],
        [290, 295, 300]]

for a, b, c in zs1:
    if((l-c) >= 0):     print(100, end=' ')
    elif((l-b) >= 0):   print(300, end=' ')
    elif((l-a) >= 0):   print(500, end=' ')
    else:               print(0, end=' ')
print()

for a, b, c in zs2:
    if((l-c) >= 0):     print(100, end=' ')
    elif((l-b) >= 0):   print(300, end=' ')
    elif((l-a) >= 0):   print(500, end=' ')
    else:               print(0, end=' ')