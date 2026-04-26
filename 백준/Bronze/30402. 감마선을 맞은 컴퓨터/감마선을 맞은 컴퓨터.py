def solve():
    for x in range(15):
        ss = list(input().split())
        for s in ss:
            if s == 'w':
                print('chunbae')
                return
            if s == 'b':
                print('nabi')
                return
            if s == 'g':
                print('yeongcheol')
                return

solve()