import sys
input = sys.stdin.readline

for _ in range(int(input())):
    n = int(input())
    rotation = list(map(str, input().rstrip().split()))
    # print(n, rotation)

    # 위 0, 아래 1, 앞 2, 뒤 3, 왼 4, 오 5
    cube = [['w']*10, ['y']*10, ['r']*10, ['o']*10, ['g']*10, ['b']*10]
    # print(cube)

    for r in rotation:
        if r[0] == 'U':
            face = 0
            target = [[[3, 3], [3, 2], [3, 1]], [[5, 3], [5, 2], [5, 1]],\
                      [[2, 3], [2, 2], [2, 1]], [[4, 3], [4, 2], [4, 1]]]
        elif r[0] == 'D':
            face = 1
            target = [[[3, 9], [3, 8], [3, 7]], [[4, 9], [4, 8], [4, 7]],\
                      [[2, 9], [2, 8], [2, 7]], [[5, 9], [5, 8], [5, 7]]] 
        elif r[0] == 'F':
            face = 2
            target = [[[0, 7], [0, 8], [0, 9]], [[5, 1], [5, 4], [5, 7]],\
                      [[1, 7], [1, 8], [1, 9]], [[4, 9], [4, 6], [4, 3]]] 
        elif r[0] == 'B':
            face = 3
            target = [[[0, 3], [0, 2], [0, 1]], [[4, 1], [4, 4], [4, 7]],\
                      [[1, 3], [1, 2], [1, 1]], [[5, 9], [5, 6], [5, 3]]] 
        elif r[0] == 'L':
            face = 4
            target = [[[0, 1], [0, 4], [0, 7]], [[2, 1], [2, 4], [2, 7]],\
                      [[1, 9], [1, 6], [1, 3]], [[3, 9], [3, 6], [3, 3]]]
        else: # r[0] == 'R':
            face = 5
            target = [[[0, 9], [0, 6], [0, 3]], [[3, 1], [3, 4], [3, 7]],\
                      [[1, 1], [1, 4], [1, 7]], [[2, 9], [2, 6], [2, 3]]]
        
        if r[1] == '-':
            target = target[::-1]
        
        tmp_backup = [0]*3
        for y in range(3):
            tmp_backup[y] = cube[target[0][y][0]][target[0][y][1]]
        # print(tmp_backup)

        # 4 -> len(target)
        for i in range(3, -1, -1):
            for y in range(3):
                if i != 0:
                    cube[target[(i+1)%4][y][0]][target[(i+1)%4][y][1]] = cube[target[i][y][0]][target[i][y][1]]
                else:
                    cube[target[(i+1)%4][y][0]][target[(i+1)%4][y][1]] = tmp_backup[y]

        target = [[1, 3, 9, 7], [2, 6, 8, 4]]
        for t in target:
            if r[1] == '-':
                t = t[::-1]
            t_backup = cube[face][t[0]]
            
            for i in range(3, -1, -1):
                if i != 0:
                    cube[face][t[(i+1)%4]] = cube[face][t[i]]
                else:
                    cube[face][t[(i+1)%4]] = t_backup

    for x in range(3):
        print(*cube[0][1+(x*3):4+(x*3)], sep='')