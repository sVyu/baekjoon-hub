def solve():
    depths = [int(input()) for _ in range(4)]

    rising, diving, cd = True, True, True
    for i in range(3):
        if depths[i] < depths[i+1]:
            diving, cd = False, False
        elif depths[i] > depths[i+1]:
            rising, cd = False, False
        else:
            rising, diving = False, False
    
    if rising: print("Fish Rising")
    elif diving: print("Fish Diving")
    elif cd: print("Fish At Constant Depth")
    else: print("No Fish")

solve()