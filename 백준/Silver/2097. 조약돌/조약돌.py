import math
N = int(input())

if N <= 4: print(4)
else:
    sqrt_N = math.sqrt(N)
    int_sqrt_N = int(sqrt_N)
    
    if sqrt_N % 1 == 0 : print(4*(int_sqrt_N-1))
    elif N <= int_sqrt_N * (int_sqrt_N+1):
        # 4*(int_sqrt_N-1)+2
        print(4*int_sqrt_N-2)
    else:
        # 4*(int_sqrt_N+1-1)
        print(4*int_sqrt_N)