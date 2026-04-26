def solve():
    n = int(input())
    species = list(input().split())
    
    m, _ = map(int, input().split())
    pos = False
    for _ in range(m):
        idxs = list(map(int, input().split()))
        p_check = False
        for i in idxs:
            if species[i-1] == 'P':
                p_check = True
                break

        if not p_check:
            pos = True
            break

    print("W") if pos else print("P")

solve()