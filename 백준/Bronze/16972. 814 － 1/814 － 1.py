def solve():
    gap = (8140*2)//28
    cnt = 0

    for x in range(29):
        nx = -8140 + x*gap
        for y in range(29):
            print(nx, -8140+y*gap)
            cnt += 1
            if cnt == 812:
                print(f'8140 {8140-gap+1}')
                print("8140 8140")
                return

solve()